# sortwords-cli

Sort words by length, then alphabetically. Ties keep input order.

```sh
python -m sortwords words.txt
```

```
$ printf 'delta\nalpha\nbb\nc\n' > words.txt
$ python -m sortwords words.txt
c
bb
alpha
delta
```

`sortwords` reads one word per line, skips blank lines, and writes the ordered list to stdout.

## How it works

Each word gets the key `(len(word), word.casefold())`. Python's stable sort keeps the original order when two words share a key, so repeated or case-only variants stay in file order.

Reverse mode reverses the key comparison but still preserves the relative order of equal keys.

## Options

| flag | default | effect |
| --- | --- | --- |
| `--reverse` | off | sort longest first and reverse alphabetical order |
| `--min-length N` | 1 | drop words shorter than N |
| `--max-length N` | unset | drop words longer than N |
| `--json` | off | emit a JSON envelope instead of plain lines |

`--min-length` must be at least 1. If both bounds are set, `--max-length` must be greater than or equal to `--min-length`.

## JSON output

`--json` prints an object with `source`, `count`, `reverse`, and `words`. The shape is described in `schema/sortwords.schema.json`.

```sh
python -m sortwords words.txt --reverse --json
```

```json
{"source":"words.txt","count":4,"reverse":true,"words":["delta","alpha","bb","c"]}
```

## Project layout

- `sortwords.py` — reader, stable sorter, CLI.
- `tests/` — unittest coverage for ordering, filters, and JSON output.
- `schema/sortwords.schema.json` — output envelope contract.
- `pyproject.toml` — console script entry point.

## Development

```sh
python -m unittest discover -s tests -v
```

The implementation uses only the Python standard library and `pathlib` for file IO.

## Limits

Input is read as UTF-8 text. Sorting uses `len()` and `casefold()`; it does not normalize Unicode. Blank lines are ignored, not treated as empty words.
