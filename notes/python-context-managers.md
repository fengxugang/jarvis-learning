# Python 上下文管理器（with 语句）

日期：2026-12-29
示例代码：`examples/python_context_managers.py`

## 它解决什么问题

资源用完必须释放：文件要关、锁要解、连接要还。手写 try/finally 容易漏，
`with` 把「进入时准备、退出时收尾」打包成一个协议，异常时也保证收尾执行。

## 两种写法

1. **类写法**：实现 `__enter__`（返回给 `as` 变量的值）和
   `__exit__(exc_type, exc, tb)`（收尾；返回 True 会吞掉异常，一般返回 False）。
2. **生成器写法**：用 `@contextlib.contextmanager` 装饰生成器函数，
   `yield` 之前是进入逻辑，`yield` 之后（放在 `finally` 里）是退出逻辑，
   写起来更短。

## 要点

- `with A() as a, B() as b:` 可以同时管理多个资源，退出顺序与进入相反。
- 常见内置用法：`open()` 关文件、`threading.Lock` 解锁、
  `decimal.localcontext()` 临时改精度。
- `__exit__` 收到异常信息但默认不处理，异常照常向外传播——收尾和处理错误是两件事。
- 临时改状态再恢复（如切换工作目录、改环境变量）也适合写成上下文管理器，
  比手动保存/恢复更不容易出错。

## 运行示例

```bash
python3 examples/python_context_managers.py
```
