'''Core sorting helpers for the sortwords CLI.'''

from __future__ import annotations

from pathlib import Path
from typing import Iterable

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
