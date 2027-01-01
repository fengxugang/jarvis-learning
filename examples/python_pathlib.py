"""Python pathlib 示例：拼接、拆解、改后缀、遍历、读写文本。

运行：python3 python_pathlib.py
只用标准库，在临时目录里演示，不污染当前目录。
"""

import tempfile
from pathlib import Path


def main() -> None:
    # 1. 拼接路径：用 / 运算符，不用手写分隔符
    base = Path("notes")
    note = base / "demo.md"
    print("拼接:", note)

    # 2. 拆解路径
    print("文件名:", note.name)        # demo.md
    print("主干名:", note.stem)        # demo
    print("后缀:", note.suffix)        # .md
    print("父目录:", note.parent)      # notes

    # 3. 改后缀：返回新对象，原路径不变
    backup = note.with_suffix(".bak")
    print("改后缀:", backup, "| 原路径仍是:", note)

    # 4. 在临时目录里真实读写 + 遍历
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "a.md").write_text("# 甲\n", encoding="utf-8")
        sub = root / "sub"
        sub.mkdir(parents=True, exist_ok=True)
        (sub / "b.md").write_text("# 乙\n", encoding="utf-8")
        (sub / "c.txt").write_text("纯文本\n", encoding="utf-8")

        print("a.md 内容:", (root / "a.md").read_text(encoding="utf-8").strip())
        print("当前目录的 .md:", sorted(p.name for p in root.glob("*.md")))
        print(
            "递归所有 .md（相对路径）:",
            sorted(str(p.relative_to(root)) for p in root.rglob("*.md")),
        )
        print("a.md 是文件吗:", (root / "a.md").is_file())
        print("sub 是目录吗:", sub.is_dir())


if __name__ == "__main__":
    main()
