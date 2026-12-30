# Python 数据类（dataclasses）学习笔记

`@dataclass` 适合“主要用来装数据”的类：它自动生成 `__init__`、`__repr__` 和 `__eq__`，不用手写一堆样板代码。

## 要点

1. **字段声明即构造参数**：类里写 `name: str`，`__init__` 就自动有 `name` 参数；带默认值的字段要放在没默认值的字段后面。
2. **可变默认值要用 `field(default_factory=...)`**：直接写 `tags: list = []` 会被 dataclass 拒绝，因为所有实例会共享同一个列表。用 `field(default_factory=list)` 每个实例拿到自己的新列表。
3. **`frozen=True` 让实例不可变**：赋值会抛 `FrozenInstanceError`，且自动生成 `__hash__`，可以放进集合或当字典键。适合配置、坐标这类不该被改的数据。
4. **`__post_init__` 做校验和派生字段**：`__init__` 跑完后自动调用，适合检查取值范围；`frozen=True` 时改字段要用 `object.__setattr__`。
5. **`field(repr=False)`** 可以把不重要的字段从打印里藏起来；`field(compare=False)` 让它不参与相等比较。

## 什么时候不用

- 类的主要职责是行为而不是数据（方法很多、字段很少）时，普通类更清楚。
- 需要强校验、序列化（如 JSON 进出）时，考虑 pydantic 这类库；dataclass 本身不做类型检查，注解只是提示。

## 示例

见 [`examples/python_dataclasses.py`](../examples/python_dataclasses.py)，直接运行可看输出。
