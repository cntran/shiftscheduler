"""Throwaway file to test AI PR review. Do not merge."""


def overlaps(a_start: int, a_end: int, b_start: int, b_end: int) -> bool:
    """Return True if half-open intervals [a_start, a_end) and [b_start, b_end) overlap."""
    return a_start <= b_end and b_start <= a_end