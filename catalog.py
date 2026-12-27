"""Report catalog changes without treating partial imports as deletions."""

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Changes:
    added: tuple[str, ...]
    removed: tuple[str, ...] | None


def compare(previous: Iterable[str], current: Iterable[str], *, complete: bool) -> Changes:
    """A missing removal list means unknown. An empty tuple means no removals."""
    old, new = set(previous), set(current)
    return Changes(
        added=tuple(sorted(new - old)),
        removed=tuple(sorted(old - new)) if complete else None,
    )
