# word-latch

A tiny checker, written in the Python standard library only. It decides whether a rewritten
line may leave in place of the original line.

```text
A rewrite may leave only if it did not move a number, a name, or a noun.
Grammar, plurals, tense, case, and a split compound may leave.
If the check holds, the original line stays. The rewrite does not get a second try.

gate(source, mouthed) -> ("send", []) or ("hold", ["number"|"word"|"digit"])
latch(source, mouthed, sender_says_send) -> the line that leaves, "send"|"hold", why

Python standard library only.
It does not understand a sentence. Pronouns are ignored.
A fair paraphrase that changes a verb is held. That is the point.
```

## Usage

```python
from word_latch.gate import gate
from word_latch.latch import latch

print(gate("Three women are traveling by foot.", "Two women are traveling by foot."))
# ('hold', ['number'])

line, decision, why = latch("A woman has a brown bookbag.", "A woman has a brown book bag.", True)
print(line, decision, why)
# A woman has a brown book bag. send []
```

On a hold, `latch` returns the original `source`. If `sender_says_send` is false, it holds too.

The on/off switch is `LATCH_ON` in `word_latch/latch.py`, or the environment variable
`WORD_LATCH` (`WORD_LATCH=0` turns the latch off). `latch()` itself does not read the switch;
`latch_enabled()` does, so a caller checks it before using the latch.

## Tests

From the repo root:

```bash
python -m unittest discover -s tests -v
```

The tests cover 13 known bad rewrites (must hold), a must-hold list of 15 more pairs (must hold),
and three split compounds, bookbag, snowball and handstand (must send).

## License

MIT. See `LICENSE`.
