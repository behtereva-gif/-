#!/usr/bin/env python3
"""Build merged ADF JSON for Confluence page 7006781442."""
import json
import re
import sys
from typing import Any

TARGET_PREFIX_JSON = r"""
[
{"type":"heading","attrs":{"level":2},"content":[{"text":"Авиакомпания","type":"text"}]},
{"type":"paragraph","content":[{"text":"Победа (Pobeda), IATA: DP","type":"text","marks":[{"type":"strong"}]}]},
{"type":"heading","attrs":{"level":2},"content":[{"text":"Ссылки на статьи (SUP), где есть информация по вынужденному/добровольному возврату и обмену","type":"text"}]},
{"type":"bulletList","content":[{"type":"listItem","content":[{"type":"paragraph","content":[{"text":"Победа / DP / Pobeda / ДР / 425","type":"text","marks":[{"type":"link","attrs":{"href":"https://aviasales.atlassian.net/wiki/spaces/SUP/pages/5397480202"}}]}]}]}]},
{"type":"expand","attrs":{"title":"Добровольный возврат"},"content":[{"type":"panel","attrs":{"panelType":"note"},"content":[{"type":"paragraph","content":[{"text":"Нельзя делать ручной возврат","type":"text","marks":[{"type":"strong"}]},{"text":", применяем ","type":"text"},{"text":"АПД.","type":"text","marks":[{"type":"strong"}]}]},{"type":"paragraph","content":[{"text":"Применение ручной маски при обмене или возврате авиабилетов/ЭМД при отсутствии оснований для ее применения: 5000 руб за каждый авиабилет/ЭМД. Если требуется использование ручной макси (автоматически не проходит), то это нужно согласовать с ","type":"text"},{"text":"gds@flypobeda.ru","type":"text","marks":[{"type":"link","attrs":{"href":"mailto:gds@flypobeda.ru"}},{"type":"underline"}]}]}]},{"type":"table","attrs":{"layout":"default"},"content":[{"type":"tableRow","content":[{"type":"tableHeader","attrs":{"colspan":1,"rowspan":1},"content":[{"type":"paragraph","content":[{"text":"Неявка","type":"text","marks":[{"type":"strong"}]}]}]},{"type":"tableCell","attrs":{"colspan":1,"rowspan":1},"content":[{"type":"paragraph","content":[{"text":"Неявка — окончание регистрации; как правило, это 40 минут до вылета.","type":"text"}]},{"type":"paragraph","content":[{"text":"Возврат должен быть проведен в GDS не позднее 24 часов до вылета рейса независимо от того, когда были сняты места. По нестандартным случаям писать в а/к. ","type":"text"}]}]}]},{"type":"tableRow","content":[{"type":"tableHeader","attrs":{"colspan":1,"rowspan":3},"content":[{"type":"paragraph","content":[{"text":"Штраф","type":"text","marks":[{"type":"strong"}]}]}]},{"type":"tableCell","attrs":{"colspan":1,"rowspan":1},"content":[{"type":"paragraph","content":[{"text":"По тарифу “Максимум”:","type":"text"}]},{"type":"bulletList","content":[{"type":"listItem","content":[{"type":"paragraph","content":[{"text":"Возможность добровольного возврата уплаченной провозной платы при расторжении договора воздушной перевозки клиентом не позднее чем за 24 (двадцать четыре) часа до вылета рейса без взимания неустойки","type":"text","marks":[{"type":"underline"}]},{"text":";","type":"text"}]}]},{"type":"listItem","content":[{"type":"paragraph","content":[{"text":"Возможность добровольного возврата уплаченной провозной платы при расторжении договора воздушной перевозки клиентом не позднее окончания регистрации на рейс со взиманием неустойки в размере 25% от примененного тарифа;","type":"text","marks":[{"type":"underline"}]}]}]}]},{"type":"paragraph","content":[{"text":"После добровольного обмена ДВ нового билета запрещен. ","type":"text"}]}]}]},{"type":"tableRow","content":[{"type":"tableCell","attrs":{"colspan":1,"rowspan":1},"content":[{"type":"paragraph","content":[{"text":"Добровольный возврат частично использованного билета в Сирене и НДС возможен, не позднее 24ч до вылета по возвращаемому сегменту. 1892032","type":"text"}]}]}]},{"type":"tableRow","content":[{"type":"tableCell","attrs":{"colspan":1,"rowspan":1},"content":[{"type":"paragraph","content":[{"text":"Тарифы «Базовый» невозвратный в любое время. ","type":"text"}]}]}]},{"type":"tableRow","content":[{"type":"tableHeader","attrs":{"colspan":1,"rowspan":1},"content":[{"type":"paragraph","content":[{"text":"Невозвратные таксы","type":"text","marks":[{"type":"strong"}]}]}]},{"type":"tableCell","attrs":{"colspan":1,"rowspan":1},"content":[{"type":"paragraph","content":[{"text":"Сбор за использование системы бронирования (YR) в случае добровольного отказа клиента не возвращается.","type":"text"}]}]}]}]}]}
]
"""

TARGET_SUFFIX_JSON = r"""
[
{"type":"bulletList","content":[
  {"type":"listItem","content":[{"type":"paragraph","content":[{"text":"Победа/Pobeda Тарифы","type":"text","marks":[{"type":"link","attrs":{"href":"https://aviasales.atlassian.net/wiki/spaces/SUP/pages/4896851034"}}]}]}]},
  {"type":"listItem","content":[{"type":"paragraph","content":[{"text":"Победа: возврат по медицинским причинам","type":"text","marks":[{"type":"link","attrs":{"href":"https://aviasales.atlassian.net/wiki/spaces/SUP/pages/4893999194"}}]}]}]},
  {"type":"listItem","content":[{"type":"paragraph","content":[{"text":"Победа/Pobeda ЛК (Мета)","type":"text","marks":[{"type":"link","attrs":{"href":"https://aviasales.atlassian.net/wiki/spaces/SUP/pages/4906713786"}}]}]}]},
  {"type":"listItem","content":[{"type":"paragraph","content":[{"text":"Победа Памятка","type":"text","marks":[{"type":"link","attrs":{"href":"https://aviasales.atlassian.net/wiki/spaces/SUP/pages/6528696616"}}]}]}]},
  {"type":"listItem","content":[{"type":"paragraph","content":[{"text":"Pobeda // DP - временная политика","type":"text","marks":[{"type":"link","attrs":{"href":"https://aviasales.atlassian.net/wiki/spaces/SUP/pages/6866141430"}}]}]}]}
]}
]
"""


def normalize_smartlinks(md: str) -> str:
    def repl(m: re.Match[str]) -> str:
        url = m.group(1).strip()
        return f"[ссылка]({url})"

    return re.sub(
        r"<custom[^>]+>(https?://[^<]+)</custom>",
        repl,
        md,
        flags=re.IGNORECASE,
    )


def text_node(t: str, marks: list[Any] | None = None) -> dict[str, Any]:
    n: dict[str, Any] = {"type": "text", "text": t}
    if marks:
        n["marks"] = marks
    return n


def parse_inline(s: str) -> list[dict[str, Any]]:
    content: list[dict[str, Any]] = []
    pos = 0
    patterns: list[tuple[str, re.Pattern[str]]] = [
        ("code", re.compile(r"`([^`]+)`")),
        ("link", re.compile(r"\[([^\]]*)\]\(([^)]+)\)")),
        ("bold", re.compile(r"\*\*([^*]+)\*\*")),
        ("em", re.compile(r"_([^_]+)_")),
    ]
    while pos < len(s):
        best = None
        best_start = len(s)
        best_kind = None
        for kind, rx in patterns:
            m = rx.search(s, pos)
            if m and m.start() < best_start:
                best = m
                best_start = m.start()
                best_kind = kind
        if best is None:
            if pos < len(s):
                content.append(text_node(s[pos:]))
            break
        if best_start > pos:
            content.append(text_node(s[pos:best_start]))
        if best_kind == "code":
            content.append(text_node(best.group(1), [{"type": "code"}]))
            pos = best.end()
        elif best_kind == "link":
            href = best.group(2)
            marks: list[dict[str, Any]] = [{"type": "link", "attrs": {"href": href}}]
            if href.startswith("mailto:"):
                marks.append({"type": "underline"})
            content.append(text_node(best.group(1) or href, marks))
            pos = best.end()
        elif best_kind == "bold":
            content.append(text_node(best.group(1), [{"type": "strong"}]))
            pos = best.end()
        elif best_kind == "em":
            content.append(text_node(best.group(1), [{"type": "em"}]))
            pos = best.end()
    return content


def paragraphs_from_block(text: str) -> list[dict[str, Any]]:
    text = text.strip()
    if not text:
        return []
    nodes: list[dict[str, Any]] = []
    for block in re.split(r"\n\n+", text):
        if not block.strip():
            continue
        content: list[dict[str, Any]] = []
        lines = block.split("\n")
        for i, line in enumerate(lines):
            if i:
                content.append({"type": "hardBreak"})
            content.extend(parse_inline(line))
        nodes.append({"type": "paragraph", "content": content})
    return nodes


def parse_markdown_table(table_md: str) -> dict[str, Any]:
    lines = [ln.rstrip() for ln in table_md.strip().splitlines() if ln.strip()]
    rows_out: list[dict[str, Any]] = []
    for line in lines:
        if re.match(r"^\|?\s*:?-{3,}", line):
            continue
        raw = line.strip()
        if not raw.startswith("|"):
            continue
        inner = raw.strip().strip("|")
        cells = [c.strip() for c in re.split(r"\s*\|\s*", inner)]
        if not cells:
            continue
        if len(cells) == 1:
            left, right = "", cells[0]
        else:
            left, right = cells[0], " | ".join(cells[1:])
        row_cells: list[dict[str, Any]] = [
            {
                "type": "tableHeader",
                "attrs": {"colspan": 1, "rowspan": 1},
                "content": paragraphs_from_block(left) if left else [{"type": "paragraph"}],
            },
            {
                "type": "tableCell",
                "attrs": {"colspan": 1, "rowspan": 1},
                "content": paragraphs_from_block(right) if right else [{"type": "paragraph"}],
            },
        ]
        rows_out.append({"type": "tableRow", "content": row_cells})
    return {"type": "table", "attrs": {"layout": "default"}, "content": rows_out}


def split_tables(md: str) -> list[str]:
    pieces: list[str] = []
    pos = 0
    table_rx = re.compile(
        r"(^\|[^\n]+\|\s*\n\|(?:\s*:?-+:?\s*\|)+\s*(?:\n\|[^\n]+\|[^\n]*)*)",
        re.MULTILINE,
    )
    for m in table_rx.finditer(md):
        if m.start() > pos:
            pieces.append(md[pos:m.start()])
        pieces.append(m.group(1))
        pos = m.end()
    if pos < len(md):
        pieces.append(md[pos:])
    return pieces


def md_fragment_to_adf(fragment: str) -> list[dict[str, Any]]:
    fragment = fragment.strip()
    if not fragment:
        return []
    if fragment == "---":
        return [{"type": "rule"}]
    t = parse_markdown_table(fragment)
    if t["content"]:
        return [t]
    return paragraphs_from_block(fragment)


def pre_table_to_nodes(pre: str) -> list[dict[str, Any]]:
    pre = pre.strip()
    if not pre:
        return []
    blocks = [b.strip() for b in re.split(r"\n\n+", pre) if b.strip()]
    nodes: list[dict[str, Any]] = []
    i = 0
    note_blocks: list[str] = []
    while i < len(blocks):
        b = blocks[i]
        if b.startswith("С 1 марта") or b.startswith("VOID EMD"):
            break
        note_blocks.append(b)
        i += 1
    if note_blocks:
        nodes.append(
            {
                "type": "panel",
                "attrs": {"panelType": "note"},
                "content": paragraphs_from_block("\n\n".join(note_blocks)),
            }
        )
    while i < len(blocks):
        b = blocks[i]
        if b.startswith("VOID EMD"):
            nodes.append(
                {"type": "panel", "attrs": {"panelType": "info"}, "content": paragraphs_from_block(b)}
            )
        elif b.startswith("С 1 марта"):
            nodes.append(
                {"type": "panel", "attrs": {"panelType": "warning"}, "content": paragraphs_from_block(b)}
            )
        else:
            nodes.extend(paragraphs_from_block(b))
        i += 1
    return nodes


def section_to_expand_content(section_md: str) -> list[dict[str, Any]]:
    section_md = section_md.strip()
    m = re.search(r"^\|", section_md, re.MULTILINE)
    if not m:
        return pre_table_to_nodes(section_md)
    pre = section_md[: m.start()]
    rest = section_md[m.start() :]
    nodes = pre_table_to_nodes(pre)
    for frag in split_tables(rest):
        nodes.extend(md_fragment_to_adf(frag))
    return nodes


def extract_sections(full_md: str) -> tuple[str, str, str]:
    full_md = normalize_smartlinks(full_md)
    m_apv = re.search(
        r"\*\*Нельзя делать ручной возврат\*\*, применяем \*\*АПВ\.\*\*",
        full_md,
    )
    m_pod = re.search(
        r"\*\*Нельзя делать ручной обмен\*\*, применяем \*\*ПОД\.\*\*",
        full_md,
    )
    m_pov = re.search(
        r"\*\*Нельзя делать ручной обмен\*\*, применяем \*\*ПОВ\.\*\*",
        full_md,
    )
    m_blv = re.search(
        r"\*\*Нельзя делать ручную корректировку\*\*, применяем \*\*БЛВ\.\*\*",
        full_md,
    )
    if not (m_apv and m_pod and m_pov and m_blv):
        sys.exit("Could not find section boundaries in markdown")
    return (
        full_md[m_apv.start() : m_pod.start()].strip(),
        full_md[m_pod.start() : m_pov.start()].strip(),
        full_md[m_pov.start() : m_blv.start()].strip(),
    )


def expand_node(title: str, content_md: str) -> dict[str, Any]:
    return {"type": "expand", "attrs": {"title": title}, "content": section_to_expand_content(content_md)}


def main() -> None:
    md_path = sys.argv[1]
    out_path = sys.argv[2]
    with open(md_path, encoding="utf-8") as f:
        full_md = f.read()
    fr, ve, fe = extract_sections(full_md)
    prefix = json.loads(TARGET_PREFIX_JSON)
    suffix = json.loads(TARGET_SUFFIX_JSON)
    doc: dict[str, Any] = {
        "type": "doc",
        "content": prefix
        + [
            expand_node("Вынужденный возврат", fr),
            expand_node("Добровольный обмен", ve),
            expand_node("Вынужденный обмен", fe),
        ]
        + suffix,
    }
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False)
    print("content nodes:", len(doc["content"]))


if __name__ == "__main__":
    main()
