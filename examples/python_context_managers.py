"""Python 上下文管理器示例：类写法与 contextlib 写法。

运行：python3 python_context_managers.py
"""

import time
from contextlib import contextmanager


class Timer:
    """类写法：实现 __enter__ / __exit__。"""

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self.start
        print(f"耗时 {self.elapsed:.4f} 秒")
        return False  # 不吞异常，异常继续向外抛


@contextmanager
def tag(name):
    """生成器写法：yield 之前是进入，之后是退出。"""
    print(f"<{name}>")
    try:
        yield
    finally:
        print(f"</{name}>")


if __name__ == "__main__":
    with Timer():
        total = sum(range(100_000))
    print("求和结果:", total)

    with tag("p"):
        print("hello")

    # 异常时 __exit__ / finally 仍会执行，资源能被释放
    try:
        with tag("div"):
            raise ValueError("演示异常")
    except ValueError as e:
        print("捕获到异常:", e)
