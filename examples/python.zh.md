# 两行 Python，哪里会出错？

[English](python.md) · [对比编程助手](../README.zh.md#task-coding)

只把下面这个代码块发给编程助手。示例不需要安装任何依赖。

```text
def latest(items, limit):
    return items[-limit:]

items 是 Python 列表，limit 是非负整数。
请返回最后 limit 项，保持原有顺序，结果必须是一个新列表。
找出一组会出错的输入，解释原因，给出最小修改。
写断言覆盖三种情况：取零项、正常取值、超出列表长度。
```

<details>
<summary>核对原因，运行参考答案</summary>

`latest([1, 2], 0)` 应返回 `[]`，实际却返回 `[1, 2]`。因为 Python 里的 `-0` 等于 `0`，从这个位置切片会复制整个列表。

```python
def latest(items, limit):
    return items[-limit:] if limit else []

items = [1, 2, 3]
assert latest(items, 0) == []
assert latest(items, 2) == [2, 3]
result = latest(items, 5)
assert result == items and result is not items
```

最后一条断言也能识别另一种错误：超长时直接返回原列表，没有复制。

</details>

**换个条件再试：** 增加一条要求：传入负数时抛出 `ValueError`。这是新需求，原题已经限定了非负整数。

**换成你的业务：** 先写明函数的输入和预期输出，让助手先给出能复现问题的测试，再评估修改方案。

[下一题：比较订阅成本](pricing.zh.md) · [全部样例](../README.zh.md#examples)
