// Chapter 29: what a job writes down, and what the database keeps of it. Sizes are in KB.
// Each save holds all the notes so far. With "changes", the notes are saved once, and in full after every 100 saves.
function savedSize({ records, kb, atOnce, changes }) {
  const all = records * kb, saves = Math.ceil(records / atOnce); let full = 0;
  for (let n = 1; n <= saves; n++) if (!changes || n % 100 == 0) full += Math.min(records, n * atOnce) * kb;
  return { notes: all, saves, saved: full + (changes ? all : 0) };
}

Object.assign(PLAY, {
  // Chapter 29: how fast the disk fills up
  growth(el) {
    const size = kb => { const [n, u] = kb >= 999.5e9 ? [kb / 1e12, 'PB'] : kb >= 999.5e6 ? [kb / 1e9, 'TB'] : kb >= 999.5e3 ? [kb / 1e6, 'GB'] : kb >= 999.5 ? [kb / 1e3, 'MB'] : [kb, 'KB']; return `${n >= 10 || Number.isInteger(n) ? Math.round(n).toLocaleString('en-GB') : n.toFixed(1)} ${u}`; };
    panel(el, `<h3>How fast does the disk fill up?</h3><p>Every save is kept, and the disk holds 2 TB.</p><div class="bars"><span>One job’s notes</span><i data-b="notes"></i><output data-o="notes"></output><span>What the database keeps of it</span><i data-b="saved" class="hot"></i><output data-o="saved"></output></div><div class="row">${range('records', 'Records that a job reads', 10, 500, 200, 10)}${range('atOnce', 'Records read in one step', 1, 200, 1)}</div><div class="row">${range('jobs', 'Jobs a day', 1000, 50000, 10000, 1000)}${tickbox('changes', 'Save only what changed')}</div><p class="say" role="status"></p>`, (v, out, say) => {
      const r = savedSize({ records: v.records, kb: 2, atOnce: v.atOnce, changes: v.changes }), top = Math.max(r.notes, r.saved), day = r.saved * v.jobs, days = 2e9 / day;
      for (const k of ['notes', 'saved']) { $(`[data-b="${k}"]`, el).style.width = r[k] / top * 100 + '%'; out(k, size(r[k])); }
      out('records', String(v.records)); out('atOnce', String(v.atOnce)); out('jobs', v.jobs.toLocaleString('en-GB'));
      say(`${r.saves == 1 ? 'One save' : `${r.saves} saves`} for each job, and ${size(day)} a day. ${days < 1 ? 'The disk is full on the first day.' : days < 365 ? `The disk is full on day ${Math.ceil(days)}.` : 'The disk lasts for more than a year.'}`);
    });
  },
});
