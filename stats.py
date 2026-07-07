"""Small dependency-free statistics helpers."""

from collections import Counter


def mean(nums):
    """Return the arithmetic mean of nums."""
    if not nums:
        raise ValueError("empty input")
    return sum(nums) / len(nums)


def median(nums):
    """Return the middle value of nums; average of the two middles for even length."""
    if not nums:
        raise ValueError("empty input")
    ordered = sorted(nums)
    n = len(ordered)
    mid = n // 2
    if n % 2 == 1:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2


def mode(nums):
    """Return the most frequent value in nums; the smallest value on ties."""
    if not nums:
        raise ValueError("empty input")
    counts = Counter(nums)
    best = max(counts.values())
    return min(value for value, count in counts.items() if count == best)
