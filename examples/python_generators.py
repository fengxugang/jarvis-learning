"""Python 生成器示例：惰性求值，省内存。

运行：python3 python_generators.py
"""

from itertools import islice


def read_lines_lazily(lines):
    """逐行产出非空行，不一次性建大列表。"""
    for line in lines:
        text = line.strip()
        if text:
            yield text


def fibonacci():
    """无限斐波那契数列，靠 islice 截取需要的个数。"""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def chunked(items, size):
    """把可迭代对象切成固定大小的块，适合分批处理。"""
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


if __name__ == "__main__":
    sample = ["  hello ", "", "world", "  ", "python"]
    print(list(read_lines_lazily(sample)))          # ['hello', 'world', 'python']
    print(list(islice(fibonacci(), 8)))             # [0, 1, 1, 2, 3, 5, 8, 13]
    print(list(chunked(range(7), 3)))               # [[0, 1, 2], [3, 4, 5], [6]]

    # 生成器表达式：求和时不建中间列表
    total = sum(n * n for n in range(5))
    print(total)                                    # 30
