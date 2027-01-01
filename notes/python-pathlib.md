# Python pathlib 学习笔记

`pathlib` 是 Python 标准库里的面向对象路径处理工具，用 `Path` 对象代替字符串拼接路径，代码更清晰，也更少踩分隔符的坑。

## 核心用法

- 拼接路径：用 `/` 运算符，例如 `Path("data") / "input.txt"`，不用手动加斜杠。
- 拆解路径：`path.name` 是文件名，`path.stem` 是不带后缀的名字，`path.suffix` 是后缀，`path.parent` 是父目录。
- 读写文本：`path.read_text(encoding="utf-8")` 和 `path.write_text(text, encoding="utf-8")` 一行搞定，不必手写 `open`。
- 判断与创建：`path.exists()` 判断是否存在，`path.mkdir(parents=True, exist_ok=True)` 递归建目录且不怕已存在。
- 遍历文件：`path.glob("*.md")` 匹配当前目录，`path.rglob("*.py")` 递归匹配子目录。
- 改后缀：`path.with_suffix(".bak")` 返回新路径，不改原对象。
- 相对与绝对：`path.resolve()` 转绝对路径，`path.relative_to(base)` 算相对路径。

## 容易踩的坑

- `Path` 是不可变对象，`with_suffix`、`parent` 等都返回新对象，原路径不变。
- 读写文本记得显式写 `encoding="utf-8"`，避免不同系统默认编码不一致。
- `glob` 返回的是生成器，要复用结果先转成 `list`。
- 判断文件还是目录用 `is_file()` / `is_dir()`，不要只看后缀猜。

## 示例代码

见 `examples/python_pathlib.py`：演示拼接、拆解、改后缀、遍历和读写文本，运行即可看到输出。
