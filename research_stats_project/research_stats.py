"""科研统计小工具：教学项目修复版。"""


def mean(values):
    """Return the arithmetic mean. Empty input must raise ValueError."""
    values = list(values)
    if not values:
        raise ValueError("mean() requires a non-empty sequence")
    return sum(values) / len(values)
