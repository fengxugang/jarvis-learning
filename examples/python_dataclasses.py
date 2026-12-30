"""Python dataclasses 示例：自动构造、默认值工厂、不可变、校验。"""

from dataclasses import dataclass, field


@dataclass
class Task:
    title: str
    done: bool = False
    # 可变默认值必须用 default_factory，否则所有实例共享同一个列表
    tags: list[str] = field(default_factory=list)

    def toggle(self) -> None:
        self.done = not self.done


@dataclass(frozen=True)
class Point:
    """frozen=True：实例不可变且可哈希，能放进集合。"""

    x: float
    y: float

    def __post_init__(self) -> None:
        # __init__ 之后自动调用，适合做校验
        if self.x < 0 or self.y < 0:
            raise ValueError("坐标不能为负数")


def main() -> None:
    a = Task("写笔记")
    b = Task("写代码", tags=["python"])
    a.tags.append("学习")
    print(a)  # 自动生成的 __repr__
    print(b)
    print("tags 互不影响:", b.tags == ["python"])

    a.toggle()
    print("toggle 后:", a.done)
    print("相等比较:", Task("写笔记") == Task("写笔记"))

    p = Point(1.0, 2.0)
    print("点集合:", {p, Point(1.0, 2.0)})  # 可哈希，重复点自动去重

    try:
        Point(-1.0, 0.0)
    except ValueError as e:
        print("校验拦截:", e)


if __name__ == "__main__":
    main()
