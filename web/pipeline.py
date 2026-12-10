"""对外接口：批量计算标签。

口径由 ``bench/probe.py`` 固定：每项输入 ``{"values": [int, ...]}``，
输出 ``{"label": sum(values) % labels}``，其中 ``labels`` 默认 12。

实现保持无状态：``process`` 只读取输入、返回新对象，不修改入参，
也不在模块级缓存任何跨批次数据，因此 ``reset`` 只需清空（无）状态。
"""

DEFAULT_LABELS = 12


def prepare(items):
    """预检批次结构；不复制、不缓存数据，避免额外内存占用。"""
    if items is None:
        raise TypeError("items must be an iterable of payloads")
    return None


def process(batch, options=None):
    """对每个 payload 求和取模，返回 ``{"label": ...}`` 列表。"""
    if not batch:
        return []
    labels = DEFAULT_LABELS
    if options:
        labels = options.get("labels", labels)
    out = []
    append = out.append
    for payload in batch:
        values = payload.get("values")
        if values is None:
            values = payload.get("tokens", ())
        append({"label": sum(values) % labels})
    return out


def reset():
    """无模块级状态，重置为空操作。"""
    return None
