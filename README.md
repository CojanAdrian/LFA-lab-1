# Laboratory Work 1

## Topic
Intro to formal languages. Regular grammars. Finite automata.

## Author
Cretu Dumitru

## Variant
Variant 8

```text
VN = {S, D, E, J}
VT = {a, b, c, d, e}
P = {
  S -> aD
  D -> dE
  D -> bJ
  J -> cS
  E -> e
  E -> aE
  D -> aE
}
```

## Project Structure

- `src/grammar.py` - grammar and finite automaton implementation
- `src/main.py` - entry point that demonstrates the implementation
- `REPORT.md` - laboratory report in Markdown

## Run

```bash
python src/main.py
```
