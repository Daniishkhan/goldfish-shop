// Runs Python inside the page, with Pyodide in a worker. Nothing you type leaves your computer.
// The worker is a data: address, because Chrome refuses a blob: one when the page is opened from a folder.
// A worker can be stopped from outside, so a loop that never ends can't freeze the page.
const PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v' + DATA.pyodide + '/full/pyodide.mjs';

const DRIVER = `
import linecache, sys, traceback

def _where(error, files):
    lines = []
    if isinstance(error, SyntaxError) and error.filename in files:
        return [f"line {error.lineno}" + (f": {error.text.strip()}" if error.text else "")]
    for frame in traceback.extract_tb(error.__traceback__):
        if frame.filename in files:
            place = "" if frame.name == "<module>" else f", in {frame.name}"
            lines.append(f"line {frame.lineno}{place}: {frame.line}")
    return lines[-6:]

def _run(prelude, code, modules):
    for name, text in modules.items():
        with open(name + ".py", "w") as f:
            f.write(text)
        sys.modules.pop(name, None)
    linecache.checkcache()
    linecache.cache["program.py"] = (len(code), None, code.splitlines(True), "program.py")
    world = {"__name__": "__main__"}
    end, why, where = "ok", "", []
    try:
        exec(compile(prelude, "hidden.py", "exec"), world)
        exec(compile(code, "program.py", "exec"), world)
    except SystemExit as stop:
        end = "ok" if stop.code in (None, 0) else "exit"
    except BaseException as error:
        end = "error"
        why = traceback.format_exception_only(error)[-1].strip()
        where = _where(error, {"program.py"})
    sys.stdout.flush()
    sys.stderr.flush()
    return end, why, "\\n".join(where)
_run
`;

const WORKER = `
import { loadPyodide } from ${JSON.stringify(PYODIDE)};
let lines = 0;
const say = text => { if (lines++ < 400) postMessage({ line: text }); };
const ready = (async () => {
  const py = await loadPyodide();
  py.setStdout({ batched: say });
  py.setStderr({ batched: say });
  const run = py.runPython(${JSON.stringify(DRIVER)});
  postMessage({ ready: true });
  return { py, run };
})();
ready.catch(e => postMessage({ failed: String(e) }));
onmessage = async ({ data }) => {
  const { py, run } = await ready;
  lines = 0;
  postMessage({ started: true });
  // asyncio.run has to wait inside Python, and that needs "stack switching" in the browser
  const waits = /\\basyncio\\b/.test(data.prelude + data.code);
  const can = 'promising' in WebAssembly;
  if (waits && !can) return postMessage({ end: 'old' });
  const modules = py.toPy(data.modules);
  const result = await (can ? run.callPromising(data.prelude, data.code, modules) : run(data.prelude, data.code, modules));
  const [end, why, where] = result.toJs();
  result.destroy(); modules.destroy();
  postMessage({ end, why, where, more: lines > 400 });
};
`;

const LIMIT = 20; // seconds
let worker = null, current = null, warm = false;

function stopPython(reason) {
  if (worker) worker.terminate();
  worker = null; warm = false;
  const job = current; current = null;
  if (job) { clearTimeout(job.timer); job.done({ end: reason, lines: job.lines }); }
}

// Runs one program. `on` hears about each line as it's printed. Resolves when it has finished.
function runPython({ prelude = '', code, modules = {} }, on = {}) {
  if (current) stopPython('stopped');
  return new Promise(done => {
    const job = current = { done, lines: [], timer: 0 };
    if (!worker) {
      try { worker = new Worker('data:text/javascript,' + encodeURIComponent(WORKER), { type: 'module' }); }
      catch (e) { current = null; return done({ end: 'failed', lines: [], why: String(e) }); }
    }
    on.waiting?.(warm);
    worker.onerror = () => stopPython('failed');
    worker.onmessage = ({ data }) => {
      if (data.ready) warm = true;
      if (current !== job) return;
      if (data.failed) return stopPython('failed');
      if (data.started) { on.started?.(); job.timer = setTimeout(() => stopPython('slow'), LIMIT * 1000); }
      if (data.line != null) { job.lines.push(data.line); on.line?.(job.lines); }
      if (data.end) { clearTimeout(job.timer); current = null; done({ ...data, lines: job.lines }); }
    };
    worker.postMessage({ prelude, code, modules });
  });
}
