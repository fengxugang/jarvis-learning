"""functools.lru_cache / cache 示例：用缓存加速重复计算。

运行：python3 python_functools_cache.py
"""
from functools import cache, lru_cache


@cache
def fib(n: int) -> int:
    """斐波那契数列：加了 cache 后从指数级降到线性级。"""
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


@lru_cache(maxsize=128)
def expensive_square(n: int) -> int:
    print(f"  真正计算 {n} 的平方")
    return n * n


if __name__ == "__main__":
    print("fib(50) =", fib(50))
    print("fib 缓存信息:", fib.cache_info())

    for value in [3, 3, 5, 3, 5]:
        print(value, "->", expensive_square(value))
    print("expensive_square 缓存信息:", expensive_square.cache_info())

    expensive_square.cache_clear()
    print("清缓存后再算 3 ->", expensive_square(3))
