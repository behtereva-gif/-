#!/usr/bin/env python3
"""Merge three expand sections from source ADF doc into target ADF doc JSON on stdin."""
import json
import sys
from typing import Any

TITLES = ("Вынужденный возврат", "Добровольный обмен", "Вынужденный обмен")


def find_expand_by_title(content: list[Any], title: str) -> dict[str, Any] | None:
    for node in content:
        if (
            isinstance(node, dict)
            and node.get("type") == "expand"
            and node.get("attrs", {}).get("title") == title
        ):
            return node
    return None


def strip_breakout_marks(node: Any) -> Any:
    if isinstance(node, dict):
        if "marks" in node:
            node["marks"] = [m for m in node["marks"] if m.get("type") != "breakout"]
        for k, v in list(node.items()):
            if k == "attrs" and isinstance(v, dict):
                node[k] = {a: b for a, b in v.items() if a != "localId"}
            elif isinstance(v, (dict, list)):
                strip_breakout_marks(v)
    elif isinstance(node, list):
        for item in node:
            strip_breakout_marks(item)
    return node


def main() -> None:
    target = json.load(sys.stdin)
    with open(sys.argv[1], encoding="utf-8") as f:
        source = json.load(f)
    src_content = source.get("content", [])
    tgt_content = target.get("content", [])
    idx_dv = None
    for i, n in enumerate(tgt_content):
        if (
            isinstance(n, dict)
            and n.get("type") == "expand"
            and n.get("attrs", {}).get("title") == "Добровольный возврат"
        ):
            idx_dv = i
            break
    if idx_dv is None:
        sys.exit("Добровольный возврат not found in target")
    out: list[Any] = list(tgt_content[: idx_dv + 1])
    for t in TITLES:
        ex = find_expand_by_title(src_content, t)
        if not ex:
            sys.exit(f"Missing expand: {t}")
        ex = json.loads(json.dumps(ex))
        strip_breakout_marks(ex)
        out.append(ex)
    # append from first bulletList after last placeholder expand in original
    rest_start = idx_dv + 1 + 3
    out.extend(tgt_content[rest_start:])
    target["content"] = out
    json.dump(target, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
