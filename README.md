test

## Statistics helpers

`stats.py` provides `mean`, `median`, and `mode` (pure stdlib). All three raise
`ValueError("empty input")` for empty input.

```python
from stats import mean, median, mode

mean([1, 2, 3, 4])    # 2.5
median([4, 1, 3, 2])  # 2.5
mode([3, 3, 1, 1, 2]) # 1 (smallest of the tied values)
```
