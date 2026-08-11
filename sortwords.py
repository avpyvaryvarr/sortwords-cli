'''Sort words by length then alphabetically with stable ties.'''

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Iterable, Sequence

DEFAULT_MIN_LENGTH = 1


def read_words(path: Path) -> list[str]:
    '''Read one word per line, dropping blank lines.'''
    try:
        text = path.read_text(encoding='utf-8')
    except OSError as exc:
        raise SystemExit(f'sortwords: cannot read {path}: {exc}') from exc
    return [line.strip() for line in text.splitlines() if line.strip()]


def sort_words(
    words: Iterable[str],
    *,
    reverse: bool = False,
    min_length: int = DEFAULT_MIN_LENGTH,
    max_length: int | None = None,
) -> list[str]:
    '''Return words ordered by length, then casefolded text.

    Python's sort is stable, so equal keys retain their input order.
    '''
    selected: list[str] = []
    for word in words:
        size = len(word)
        if size < min_length:
            continue
        if max_length is not None and size > max_length:
            continue
        selected.append(word)
    return sorted(selected, key=lambda word: (len(word), word.casefold()), reverse=reverse)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog='sortwords',
        description='Sort words by length then alphabetically.',
    )
    parser.add_argument('path', type=Path, help='file with one word per line')
    parser.add_argument('--reverse', action='store_true', help='reverse the final order')
    parser.add_argument('--min-length', type=int, default=DEFAULT_MIN_LENGTH, metavar='N')
    parser.add_argument('--max-length', type=int, default=None, metavar='N')
    parser.add_argument('--json', action='store_true', help='emit a JSON envelope')
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.min_length < 1:
        parser.error('--min-length must be >= 1')
    if args.max_length is not None and args.max_length < args.min_length:
        parser.error('--max-length must be >= --min-length')

    words = read_words(args.path)
    ordered = sort_words(
        words,
        reverse=args.reverse,
        min_length=args.min_length,
        max_length=args.max_length,
    )
    if args.json:
        payload = {
            'source': str(args.path),
            'count': len(ordered),
            'reverse': args.reverse,
            'words': ordered,
        }
        print(json.dumps(payload, ensure_ascii=False))
    else:
        for word in ordered:
            print(word)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
