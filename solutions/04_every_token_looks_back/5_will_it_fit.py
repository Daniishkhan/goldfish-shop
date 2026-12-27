# Exercise 4.5: Will it fit? (about 30 minutes)
#
# A supplier wants to sell you some cards. Write the sum that tells you how many you need,
# from the `config.json` that comes with an open model.
#
# `plan(config, parameters, card_gb, people, tokens)` returns a dict with these keys:
#
# - `bytes_per_token`: what the notes on one token take, in all the layers
# - `people_per_card`: how many people fit on one card at once, if each has `tokens`
#   tokens of their own. If the model itself doesn't fit, that's 0.
# - `cards`: how many cards `people` need, all at once. If a card has no room for even
#   one person, it's `None`.
#
# What you need to know:
#
# - Each card holds the whole model. `parameters` is how many numbers that is.
# - `torch_dtype` says how each number is stored, in the model and in the notes:
#   `bfloat16` and `float16` take 2 bytes, and `float32` takes 4.
# - Leave 8 GB of every card for everything else. A GB is 1,000,000,000 bytes.
# - The notes have a key and a value for each layer (`num_hidden_layers`) and each
#   key/value head (`num_key_value_heads`). Each of them is `head_dim` numbers long.
# - Some configs leave two of these out. Without `num_key_value_heads`, there are as
#   many as `num_attention_heads`. Without `head_dim`, it's `hidden_size` divided by
#   `num_attention_heads`.
# - One person's notes all have to be on one card.


def plan(config: dict, parameters: int, card_gb: int,
         people: int, tokens: int) -> dict:
    size = 4 if config["torch_dtype"] == "float32" else 2
    heads = config["num_attention_heads"]
    pairs = config.get("num_key_value_heads", heads)
    numbers = config.get("head_dim", config["hidden_size"] // heads)
    token = 2 * config["num_hidden_layers"] * pairs * numbers * size
    room = (card_gb - 8) * 10**9 - parameters * size
    fit = max(0, room // (token * tokens))
    return {
        "bytes_per_token": token,
        "people_per_card": fit,
        "cards": -(-people // fit) if fit else None,
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


llama_8b = {"hidden_size": 4096, "num_hidden_layers": 32, "num_attention_heads": 32, "num_key_value_heads": 8, "head_dim": 128, "torch_dtype": "bfloat16"}
qwen_4b = {"hidden_size": 2560, "num_hidden_layers": 36, "num_attention_heads": 32, "num_key_value_heads": 8, "head_dim": 128, "torch_dtype": "bfloat16"}
old_7b = {"hidden_size": 4096, "num_hidden_layers": 32, "num_attention_heads": 32, "torch_dtype": "float16"}
test_1b = {"hidden_size": 2048, "num_hidden_layers": 16, "num_attention_heads": 32, "num_key_value_heads": 8, "torch_dtype": "float32"}


def shown(config, *rest):
    p = plan(config, *rest)
    return [p.get(k, "missing") for k in ("bytes_per_token", "people_per_card", "cards")]


check("the chapter's model: seven lawyers, 100,000 tokens each", shown(llama_8b, 8_000_000_000, 80, 7, 100_000), [131072, 4, 2])
check("eight lawyers still fit on two cards", shown(llama_8b, 8_000_000_000, 80, 8, 100_000), [131072, 4, 2])
check("and nine need a third", shown(llama_8b, 8_000_000_000, 80, 9, 100_000), [131072, 4, 3])
check("a config whose head_dim isn't hidden_size / heads", shown(qwen_4b, 4_000_000_000, 80, 30, 20_000), [147456, 21, 2])
check("an older one, with no key/value heads and no head_dim", shown(old_7b, 7_000_000_000, 80, 40, 8_000), [524288, 13, 4])
check("one that's stored in float32", shown(test_1b, 1_000_000_000, 24, 100, 4_000), [65536, 45, 3])
check("a model that's too big for the card", shown(llama_8b, 70_000_000_000, 80, 7, 100_000), [131072, 0, None])
check("the model fits, and nobody's contract does", shown(llama_8b, 8_000_000_000, 32, 3, 100_000), [131072, 0, None])
check("one person", shown(llama_8b, 8_000_000_000, 48, 1, 100_000), [131072, 1, 1])
