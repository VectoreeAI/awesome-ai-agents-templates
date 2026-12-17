# Review a two-line Python function

[中文](python.zh.md) · [Compare coding agents](../README.md#task-coding)

Give a coding assistant only this block. The example needs no dependencies.

```text
def latest(items, limit):
    return items[-limit:]

items is a Python list. limit is a nonnegative integer.
Return the last limit items in their original order as a new list.
Find one failing input, explain the cause and make the smallest fix.
Show assertions for zero, a normal limit and an oversized limit.
```

<details>
<summary>Check the diagnosis and run a reference solution</summary>

`latest([1, 2], 0)` returns `[1, 2]` instead of `[]`. In Python, `-0` is `0`, so slicing from that index copies the whole list.

```python
def latest(items, limit):
    return items[-limit:] if limit else []

items = [1, 2, 3]
assert latest(items, 0) == []
assert latest(items, 2) == [2, 3]
result = latest(items, 5)
assert result == items and result is not items
```

The last assertion also catches a shortcut that returns the original list by reference.

</details>

**Try a variation:** Require negative limits to raise `ValueError`. That's a new requirement, not a bug in the original contract.

**Use it at work:** Give the assistant your function's contract first. Ask for a failing test before accepting a patch.

[Next: compare subscription costs](pricing.md) · [All examples](../README.md#examples)
