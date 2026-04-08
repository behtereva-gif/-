#!/usr/bin/env python3
"""Emit full ADF doc JSON for Confluence page 7006781442 (draft task page)."""
import json
from typing import Any

from build_confluence_adf import TARGET_PREFIX_JSON, TARGET_SUFFIX_JSON


def T(s: str, marks: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    n: dict[str, Any] = {"type": "text", "text": s}
    if marks:
        n["marks"] = marks
    return n


def P(*parts: dict[str, Any]) -> dict[str, Any]:
    return {"type": "paragraph", "content": list(parts)}


def link(url: str, label: str | None = None) -> dict[str, Any]:
    return T(label or url, [{"type": "link", "attrs": {"href": url}}])


def mail(email: str) -> dict[str, Any]:
    return T(email, [{"type": "link", "attrs": {"href": f"mailto:{email}"}}, {"type": "underline"}])


def inline_card(url: str) -> dict[str, Any]:
    return {"type": "inlineCard", "attrs": {"url": url}}


def table_2col(rows: list[tuple[str, list[dict[str, Any]]]]) -> dict[str, Any]:
    """rows: (header_left, right_cell_content as list of block nodes)"""
    trs: list[dict[str, Any]] = []
    for left, right_blocks in rows:
        trs.append(
            {
                "type": "tableRow",
                "content": [
                    {
                        "type": "tableHeader",
                        "attrs": {"colspan": 1, "rowspan": 1},
                        "content": [P(T(left, [{"type": "strong"}]))],
                    },
                    {
                        "type": "tableCell",
                        "attrs": {"colspan": 1, "rowspan": 1},
                        "content": right_blocks,
                    },
                ],
            }
        )
    return {"type": "table", "attrs": {"layout": "default"}, "content": trs}


def expand(title: str, inner: list[dict[str, Any]]) -> dict[str, Any]:
    return {"type": "expand", "attrs": {"title": title}, "content": inner}


def forced_return_expand() -> dict[str, Any]:
    # Exact ADF copy of Confluence page 5397480202 expand "Вынужденный возврат".
    # localId fields are omitted as auto-metadata.
    return {
        "type": "expand",
        "attrs": {"title": "Вынужденный возврат"},
        "marks": [{"type": "breakout", "attrs": {"mode": "wide", "width": 760}}],
        "content": [
            {
                "type": "panel",
                "attrs": {"panelType": "note"},
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {"text": "Нельзя делать ручной возврат", "type": "text", "marks": [{"type": "strong"}]},
                            {"text": ", применяем ", "type": "text"},
                            {"text": "АПВ.", "type": "text", "marks": [{"type": "strong"}]},
                        ],
                    },
                    {
                        "type": "paragraph",
                        "content": [
                            {
                                "text": "Применение ручной маски при обмене или возврате авиабилетов/ЭМД при отсутствии оснований для ее применения: 5000 руб за каждый авиабилет/ЭМД. Если требуется использование ручной макси (автоматически не проходит), то это нужно согласовать с ",
                                "type": "text",
                            },
                            {
                                "text": "gds@flypobeda.ru",
                                "type": "text",
                                "marks": [
                                    {"type": "underline"},
                                    {"type": "link", "attrs": {"href": "mailto:gds@flypobeda.ru"}},
                                ],
                            },
                        ],
                    },
                    {
                        "type": "paragraph",
                        "content": [
                            {
                                "text": "Привозврате в NDC Победа, EMD оформленные в а/к автоматически возвращаются и сумма уходит пассажирам на карту оплаты.",
                                "type": "text",
                            }
                        ],
                    },
                ],
            },
            {
                "type": "panel",
                "attrs": {"panelType": "warning"},
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {
                                "text": "С 1 марта 2026 года признак ВВ появляется в брони при задержке от 30 минут (",
                                "type": "text",
                            },
                            {
                                "text": "пруф",
                                "type": "text",
                                "marks": [
                                    {
                                        "type": "link",
                                        "attrs": {"href": "https://aviasales.freshdesk.com/a/tickets/3256063"},
                                    }
                                ],
                            },
                            {"text": ")", "type": "text"},
                        ],
                    }
                ],
            },
            {
                "type": "table",
                "attrs": {"layout": "default", "width": 760},
                "marks": [{"type": "fragment", "attrs": {}}],
                "content": [
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 1,
                                    "colwidth": [140],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "Неявка", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [590],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Неявка — окончание регистрации; как правило, это 40 минут до вылета.",
                                                "type": "text",
                                            }
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Сроки вынужденного отказа в случаях, предусмотренных пунктами 8.1, 8.2, 8.3 ",
                                                "type": "text",
                                            },
                                            {
                                                "text": "Правил",
                                                "type": "text",
                                                "marks": [
                                                    {
                                                        "type": "link",
                                                        "attrs": {
                                                            "href": "https://www.flypobeda.ru/information/transport-regulations"
                                                        },
                                                    }
                                                ],
                                            },
                                            {
                                                "text": " (п.8.4 Правил): до окончания регистрации на рейс, а в случае задержки рейса – до фактического отправления рейса.\u00a0",
                                                "type": "text",
                                            },
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Если допущена неявка на рейс, то при обращении агента возврат может быть подтвержден только при предъявлении посадочного талона с пометкой о задержке рейса или справки из аэропорта о задержке рейса.",
                                                "type": "text",
                                            }
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Если клиент не может предоставить агенту один из подтверждающих документов, то рассмотрение обращения о возврате возможно только через претензионное обращение от клиента.",
                                                "type": "text",
                                            }
                                        ],
                                    },
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 1,
                                    "colwidth": [140],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "Изм. расп.", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [590],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Для билетов оформленных до 28.02.2026",
                                                "type": "text",
                                                "marks": [
                                                    {"type": "backgroundColor", "attrs": {"color": "#f8e6a0"}},
                                                    {"type": "strong"},
                                                ],
                                            },
                                            {"type": "hardBreak"},
                                            {"text": "ВВ по отмене/изменению времени вылета может производиться агентами только ", "type": "text"},
                                            {
                                                "text": "при наличии на сегменте признака ВВ (даже если изменения были закреплены)",
                                                "type": "text",
                                                "marks": [{"type": "strong"}],
                                            },
                                            {
                                                "text": ", или если нарушена стыковка с рейсами ДР или рейсом под кодом СУ (в рамках соглашения М1). Места в бронировании в любом случае должны быть сняты до вылета, как на оригинальном рейсе, так и на альтернативных рейсах.",
                                                "type": "text",
                                            },
                                            {"type": "hardBreak"},
                                            {"text": "Для NDC", "type": "text", "marks": [{"type": "em"}]},
                                            {"type": "hardBreak"},
                                            {
                                                "text": "При наличии на одном из сегментов признака ВВ, разрешается",
                                                "type": "text",
                                                "marks": [{"type": "strong"}],
                                            },
                                            {"text": "  оформить полный возврат\u00a0билета (", "type": "text"},
                                            {
                                                "text": "при условии если места сняты до окончания регистрации",
                                                "type": "text",
                                                "marks": [{"type": "em"}],
                                            },
                                            {"text": ") ", "type": "text"},
                                            {"type": "hardBreak"},
                                            {
                                                "text": "Ссылка на пример",
                                                "type": "text",
                                                "marks": [{"type": "link", "attrs": {"href": "https://aviasales.freshdesk.com/a/tickets/2595041"}}],
                                            },
                                            {"text": " ", "type": "text"},
                                            {
                                                "text": "Комментарий ",
                                                "type": "text",
                                                "marks": [{"type": "link", "attrs": {"href": "https://aviasales.freshdesk.com/a/tickets/2619127"}}],
                                            },
                                            {"text": "а/к", "type": "text"},
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Если индикатор ВВ на первом перелете, пассажир хочет возврат первого перелёта и воспользоваться обратным",
                                                "type": "text",
                                                "marks": [{"type": "strong"}],
                                            },
                                            {
                                                "text": " - снимаем места на участке с индикатором ВВ и после завершения обратного перелета оформляем вынужденный возврат первого сегмента. ",
                                                "type": "text",
                                            },
                                            {
                                                "text": "Ссылка ",
                                                "type": "text",
                                                "marks": [{"type": "link", "attrs": {"href": "https://aviasales.freshdesk.com/a/tickets/2348869"}}],
                                            },
                                            {"text": "на пример. ", "type": "text"},
                                            {"type": "hardBreak"},
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Для билетов оформленных после 01.03.2026",
                                                "type": "text",
                                                "marks": [
                                                    {"type": "backgroundColor", "attrs": {"color": "#fedec8"}},
                                                    {"type": "strong"},
                                                ],
                                            }
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {"text": "Вын. отказом пассажира от перевозки признается отказ в связи с: ", "type": "text"},
                                            {"type": "hardBreak"},
                                            {"text": "- отменой рейса; ", "type": "text"},
                                            {"type": "hardBreak"},
                                            {"text": "- задержкой рейса, указанного в билете, ", "type": "text"},
                                            {
                                                "text": "более чем на тридцать минут от указанного в билете времени отправления рейса; ",
                                                "type": "text",
                                                "marks": [{"type": "strong"}],
                                            },
                                            {"type": "hardBreak"},
                                            {
                                                "text": "- отправлением рейса ранее указанного в билете времени отправления рейса; изменением перевозчиком маршрута перевозки;",
                                                "type": "text",
                                            },
                                            {"type": "hardBreak"},
                                            {
                                                "text": "- несостоявшейся перевозкой пассажира из-за невозможности предоставить ему место на рейс и дату, указанные в билете;",
                                                "type": "text",
                                            },
                                            {"type": "hardBreak"},
                                            {
                                                "text": "- несостоявшейся перевозкой пассажира на воздушном судне, вызванной задержкой пассажира в аэропорту из-за продолжительности проведения его досмотра, если при досмотре багажа или личном досмотре пассажира не было обнаружено ",
                                                "type": "text",
                                            },
                                            {
                                                "text": "запрещенных",
                                                "type": "text",
                                                "marks": [
                                                    {"type": "underline"},
                                                    {
                                                        "type": "link",
                                                        "attrs": {
                                                            "href": "https://www.consultant.ru/document/cons_doc_LAW_71492/3da91ebf3dcae1336bdf34ed637648fee8576e16/#"
                                                        },
                                                    },
                                                ],
                                            },
                                            {"text": " к перевозке веществ и предметов;", "type": "text"},
                                            {"type": "hardBreak"},
                                            {"text": "- необеспечением перевозчиком стыковки рейсов в случае выполнения единой перевозки.", "type": "text"},
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {"type": "hardBreak"},
                                            {"text": "Если пассажир воспользовался рейсом, по которому были изменени", "type": "text", "marks": [{"type": "strong"}]},
                                            {"text": "я, то по другим сегментам нельзя ВВ (если по ним нет изменений)", "type": "text"},
                                            {"type": "hardBreak"},
                                            {"type": "hardBreak"},
                                            {"text": "ЕСЛИ СЕГМЕНТЫ ОФОРМЛЕНЫ В РАЗНЫМИ БИЛЕТАМИ, ", "type": "text"},
                                            {
                                                "text": "ВЫНУЖДЕННЫЕ ИЗМЕНЕНИЯ ПО ОДНОМУ\u00a0ИЗ БИЛЕТОВ НЕ ЯВЛЯЮТСЯ ОСНОВАНИЕМ ДЛЯ ВЫНУЖДЕННОГО ОБМЕНА/ВОЗВРАТ",
                                                "type": "text",
                                                "marks": [{"type": "strong"}],
                                            },
                                            {
                                                "text": " ПО ДРУГОМУ\u00a0\u00a0\u00a0\u00a0 ОТДЕЛЬНОМУ БИЛЕТУ. КАЖДЫЙ БИЛЕТ ЯВЛЯЕТСЯ ОТДЕЛЬНЫМ ДОГОВОРОМ ПЕРЕВОЗКИ.",
                                                "type": "text",
                                            },
                                        ],
                                    },
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 1,
                                    "colwidth": [140],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "ВВ по мед.", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [590],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Отправить медицинские доки для согласования ВВ по мед нужно в течение 90 дней с даты вылета рейса. ",
                                                "type": "text",
                                            },
                                            {"type": "hardBreak"},
                                            {"type": "hardBreak"},
                                            {"text": "В целях ", "type": "text"},
                                            {"text": "улучшения и ускорения", "type": "text", "marks": [{"type": "underline"}]},
                                            {
                                                "text": " процесса согласования вынужденных возвратов по причинам клиента (медицинские показания, мобилизация и другие причины, требующие предоставления подтверждающих документов",
                                                "type": "text",
                                            },
                                            {"text": ") по авиабилетам, оформленным в рамках прямых соглашений", "type": "text", "marks": [{"type": "underline"}]},
                                            {"text": ", мы создали отдельный почтовый ящик - ", "type": "text"},
                                            {
                                                "text": "gdsmedrefund@flypobeda.ru",
                                                "type": "text",
                                                "marks": [{"type": "strong"}, {"type": "link", "attrs": {"href": "mailto:gdsmedrefund@flypobeda.ru"}}],
                                            },
                                            {"text": ".", "type": "text"},
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {"text": "Требования и инструкция ", "type": "text"},
                                            {"type": "inlineCard", "attrs": {"url": "https://aviasales.atlassian.net/wiki/spaces/SUP/pages/4893999194"}},
                                            {"text": " ", "type": "text"},
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Вынужденный возврат возможен при болезни пассажира или совместно следующего с пассажиром близкого родственника. Для этого агент аннулирует места в бронировании до вылета и создаёт запрос на возврат в TCH-коннект, приложив требуемые перевозчиком документы для подтверждения болезни. ",
                                                "type": "text",
                                            }
                                        ],
                                    },
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 1,
                                    "colwidth": [140],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "ВВ по смерти", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [590],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "При смерти близкого родственника агент аннулирует места до вылета рейса и создаёт запрос на возврат в TCH-коннект, приложив к запросу свидетельство о смерти и документы, подтверждающие родство пассажира и усопшего. При смерти самого пассажира возврат производится только наследникам при предъявлении нотариально удостоверенной копии свидетельства о праве на наследство в виде стоимости неиспользованного билета. В этом случае агент создаёт запрос на возврат в TCH-коннект, приложив документы о родстве, свидетельство о смерти и нотариальный документ, содержащий сумму билета и/или услуг, оформленных на усопшего. ",
                                                "type": "text",
                                            }
                                        ],
                                    }
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 1,
                                    "colwidth": [140],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "Виза, запреты", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [590],
                                },
                                "content": [
                                    {"type": "paragraph", "content": [{"text": "Не рассматривают ВВ по отказу в визе.", "type": "text"}]}
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 1,
                                    "colwidth": [140],
                                },
                                "content": [{"type": "paragraph", "content": [{"text": "Дубль", "type": "text", "marks": [{"type": "strong"}]}]}],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [590],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Никогда",
                                                "type": "text",
                                                "marks": [{"type": "textColor", "attrs": {"color": "#ff5630"}}, {"type": "strong"}],
                                            },
                                            {"text": " ", "type": "text", "marks": [{"type": "textColor", "attrs": {"color": "#ff5630"}}]},
                                            {
                                                "text": "не запрашиваем ВВ сами и не рекомендуем пассажиру обратиться в а/к! Победа выставляет ADM 5.000 руб. за каждый обнаруженный дубликат.",
                                                "type": "text",
                                            },
                                        ],
                                    }
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 2,
                                    "colwidth": [140],
                                },
                                "content": [{"type": "paragraph", "content": [{"text": "Специфика", "type": "text", "marks": [{"type": "strong"}]}]}],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [590],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "ВВ переписанных (вынужденно) через а/к билетов производится так же через а/к, места должны быть сняты до вылета. Требуется уточнение актуальности инфо в а/к.",
                                                "type": "text",
                                            }
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "ВВ добровольно переписанных билетов (например корр ФИО) производятся с удержанием таксы SA. ",
                                                "type": "text",
                                            },
                                            {"type": "hardBreak"},
                                            {"type": "hardBreak"},
                                            {"text": "Если пассажир хочет сохранить 2й перелёт в единой брони, ", "type": "text"},
                                            {"text": "необходимо добавить ремарку", "type": "text", "marks": [{"type": "strong"}]},
                                            {"text": ". Если вылет близко, снимаем места и затем ", "type": "text"},
                                            {"text": "оформляем запрос через а/к на внесение информационной  ремарки", "type": "text", "marks": [{"type": "strong"}]},
                                            {"text": ".", "type": "text"},
                                            {"type": "hardBreak"},
                                            {"text": "*неважно в какой последовательности будут сняты места и добавлена ремарка. ", "type": "text"},
                                            {"type": "hardBreak"},
                                            {"type": "hardBreak"},
                                            {"text": "Если билет выписан в NDC, места при необходимости можно снять в Сирене ", "type": "text"},
                                            {"text": "только в исключительных случаях во избежание убытков", "type": "text", "marks": [{"type": "strong"}]},
                                            {"text": ". ", "type": "text"},
                                        ],
                                    },
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [590],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Если у пассажира разные брони, а/к не подтверждает ВВ по второй брони, если в первой есть основания для ВВ, а во второй - нет. ",
                                                "type": "text",
                                            }
                                        ],
                                    }
                                ],
                            }
                        ],
                    },
                ],
            },
        ],
    }


def voluntary_exchange_expand() -> dict[str, Any]:
    # Exact ADF copy of Confluence page 5397480202 expand "Добровольный обмен".
    # localId fields are omitted as auto-metadata.
    return {
        "type": "expand",
        "attrs": {"title": "Добровольный обмен"},
        "marks": [{"type": "breakout", "attrs": {"mode": "wide", "width": 760}}],
        "content": [
            {
                "type": "panel",
                "attrs": {"panelType": "note"},
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {"text": "Нельзя делать ручной обмен", "type": "text", "marks": [{"type": "strong"}]},
                            {"text": ", применяем ", "type": "text"},
                            {"text": "ПОД.", "type": "text", "marks": [{"type": "strong"}]},
                        ],
                    },
                    {
                        "type": "paragraph",
                        "content": [
                            {
                                "text": "Применение ручной маски при обмене или возврате авиабилетов/ЭМД при отсутствии оснований для ее применения: 5000 руб за каждый авиабилет/ЭМД. Если требуется использование ручной макси (автоматически не проходит), то это нужно согласовать с ",
                                "type": "text",
                            },
                            {
                                "text": "gds@flypobeda.ru",
                                "type": "text",
                                "marks": [
                                    {"type": "underline"},
                                    {"type": "link", "attrs": {"href": "mailto:gds@flypobeda.ru"}},
                                ],
                            },
                        ],
                    },
                ],
            },
            {
                "type": "table",
                "attrs": {"layout": "default", "width": 760},
                "content": [
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 1,
                                    "colwidth": [129],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "Неявка", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [601],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Неявка — окончание регистрации; как правило, это 40 минут до вылета.",
                                                "type": "text",
                                            }
                                        ],
                                    }
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 3,
                                    "colwidth": [129],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "Штраф", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [601],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "Штраф за каждый изменяемый сегмент.", "type": "text"}],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {"text": "Обмен возможен только в брони ", "type": "text"},
                                            {
                                                "text": "с подтвержденными сегментами. ",
                                                "type": "text",
                                                "marks": [{"type": "strong"}],
                                            },
                                            {
                                                "text": "Если места сняты (вне зависимости более 48 часов или нет) обмен запрещен.",
                                                "type": "text",
                                            },
                                        ],
                                    },
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [601],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Если выполняется добровольный обмен билета, к которому есть ассоциированный ЭМД, то необходимо сначала выполнить добровольный обмен билета, а затем вынужденный обмен ЭМД.",
                                                "type": "text",
                                                "marks": [{"type": "strong"}],
                                            },
                                            {"type": "hardBreak"},
                                            {
                                                "text": "Если на новом рейсе выбранное место в салоне ВС занято, разрешено произвести вынужденный возврат по услуге Выбор места.",
                                                "type": "text",
                                            },
                                            {"type": "hardBreak"},
                                            {
                                                "text": "Информация обновлена в Истоке и в ИА/ДР, просим использовать в работе.",
                                                "type": "text",
                                            },
                                        ],
                                    }
                                ],
                            }
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [601],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Добровольный обмен частично использованного билета в Сирене и НДС возможен, не позднее 24ч до вылета по возвращаемому сегменту. ",
                                                "type": "text",
                                            }
                                        ],
                                    }
                                ],
                            }
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 1,
                                    "colwidth": [129],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "Тариф и таксы", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [601],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Если тариф одинаковый, но понизился эквивалент, то берём класс бронирования выше. Если есть RBD ниже, но тариф выше на каждом из меняемых участков, то такой обмен можно производить. (#",
                                                "type": "text",
                                            },
                                            {
                                                "text": "2232336",
                                                "type": "text",
                                                "marks": [
                                                    {"type": "underline"},
                                                    {"type": "link", "attrs": {"href": "https://aviasales.freshdesk.com/a/tickets/2232336"}},
                                                ],
                                            },
                                            {"text": ")", "type": "text"},
                                        ],
                                    }
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 1,
                                    "colwidth": [129],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "Рерутинг", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [601],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {"text": "В случае ", "type": "text"},
                                            {"text": "изменения маршрута", "type": "text", "marks": [{"type": "underline"}]},
                                            {
                                                "text": " по тарифу «Максимум» взимается как штраф за обмен, так и разница по тарифу.",
                                                "type": "text",
                                            },
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "МВЛ на ВВЛ менять можно. Новый тариф ВВЛ должен быть не ниже эквивалента в рублях первоначального билета. При обмене можно менять кол-во полетных сегментов.",
                                                "type": "text",
                                            }
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {"text": "При обмене можно менять кол-во полетных сегментов.", "type": "text"},
                                            {"type": "hardBreak"},
                                            {"text": "Можно менять RT на OW. Новый тариф — равен или выше старого.", "type": "text"},
                                        ],
                                    },
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 1,
                                    "colwidth": [129],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "Апгрейд/даунгрейд", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [601],
                                },
                                "content": [{"type": "paragraph"}],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 1,
                                    "colwidth": [129],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "Специфика", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [601],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {"text": "ООО «Авиакомпания «Победа» обращает ваше внимание на то, что с ", "type": "text"},
                                            {"text": "30.10.25", "type": "text", "marks": [{"type": "strong"}]},
                                            {"text": " внесены изменения в части тарифов и сборов при продаже билетов на бланке СПД СВВТ: ", "type": "text"},
                                            {"text": "сбор YR заменен на сбор SA", "type": "text", "marks": [{"type": "strong"}]},
                                            {"text": ", ", "type": "text"},
                                            {"text": "изменены применяемые коды тарифа", "type": "text", "marks": [{"type": "strong"}]},
                                            {"text": ": код тарифа содержит суффикс – AG.", "type": "text"},
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Данные изменения могут влиять на возможность автоматического добровольного обмена согласно УПТ для билетов оформленных до 30.10.25. ",
                                                "type": "text",
                                            },
                                            {"text": "Разрешаем ", "type": "text", "marks": [{"type": "strong"}]},
                                            {"text": "только в данных случаях", "type": "text", "marks": [{"type": "underline"}, {"type": "strong"}]},
                                            {"text": " использовать ручные операции для обмена (запрос ПОРФ) и оставлять комментарий в свободной форме с ссылкой на данную телеграмму.", "type": "text", "marks": [{"type": "strong"}]},
                                        ],
                                    },
                                ],
                            },
                        ],
                    },
                ],
            },
        ],
    }


def forced_exchange_expand() -> dict[str, Any]:
    # Exact ADF copy of Confluence page 5397480202 expand "Вынужденный обмен".
    # localId fields are omitted as auto-metadata.
    return {
        "type": "expand",
        "attrs": {"title": "Вынужденный обмен"},
        "marks": [{"type": "breakout", "attrs": {"mode": "full-width", "width": 760}}],
        "content": [
            {
                "type": "panel",
                "attrs": {"panelType": "note"},
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {"text": "Нельзя делать ручной обмен", "type": "text", "marks": [{"type": "strong"}]},
                            {"text": ", применяем ", "type": "text"},
                            {"text": "ПОВ.", "type": "text", "marks": [{"type": "strong"}]},
                        ],
                    },
                    {
                        "type": "paragraph",
                        "content": [
                            {
                                "text": "Применение ручной маски при обмене или возврате авиабилетов/ЭМД при отсутствии оснований для ее применения: 5 000 рублей за каждый авиабилет/ЭМД. Если требуется использование ручной макси (автоматически не проходит), то это нужно согласовать с ",
                                "type": "text",
                            },
                            {
                                "text": "gds@flypobeda.ru",
                                "type": "text",
                                "marks": [
                                    {"type": "underline"},
                                    {"type": "link", "attrs": {"href": "mailto:gds@flypobeda.ru"}},
                                ],
                            },
                        ],
                    },
                ],
            },
            {
                "type": "panel",
                "attrs": {"panelType": "info"},
                "content": [
                    {
                        "type": "paragraph",
                        "content": [{"text": "VOID EMD доступен до конца суток, не 30 минут как билет. ", "type": "text"}],
                    }
                ],
            },
            {
                "type": "panel",
                "attrs": {"panelType": "warning"},
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {"text": "С 1 марта 2026 года признак ВВ появляется в брони при задержке от 30 минут (", "type": "text"},
                            {
                                "text": "пруф",
                                "type": "text",
                                "marks": [{"type": "link", "attrs": {"href": "https://aviasales.freshdesk.com/a/tickets/3256063"}}],
                            },
                            {"text": ")", "type": "text"},
                        ],
                    }
                ],
            },
            {
                "type": "table",
                "attrs": {"layout": "default", "width": 760},
                "content": [
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 1,
                                    "colwidth": [122],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "Неявка", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [608],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {"text": "Неявка — окончание регистрации; как правило, это 40 минут до вылета.", "type": "text"}
                                        ],
                                    }
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 1,
                                    "colwidth": [122],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "Время переноса", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [608],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {"text": "Вынужденные обмены производятся ", "type": "text"},
                                            {"text": "когда на сегментах есть ВВ", "type": "text", "marks": [{"type": "strong"}]},
                                            {
                                                "text": " (или нарушена стыковка с рейсом ДР или СУ (в рамках соглашения М1). Если изменения затрагивают один сегмент в бронировании, допускается вынужденный обмен и по другим сегментам. ",
                                                "type": "text",
                                            },
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Для бронирований, оформленных в рамках соглашения М1 (признак такой перевозки — туркод 99А) со стыковкой с рейсами под кодом СУ — в случае изменения времени, задержки или отмены рейса — как ДР, так и СУ — допускается вынужденный обмен билета. ",
                                                "type": "text",
                                            }
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {
                                                "text": "Вынужденный обмен производится по правилам того перевозчика, на чьем стоке оформлен билет. Если перевозчиком предложена альтернативная перевозка, необходимо проверить билет, если он не был ревалидирован перевозчиком на новые данные, то агенту необходимо переоформить билет, если клиент согласен с новым маршрутом/датой/временем.",
                                                "type": "text",
                                            },
                                            {"type": "hardBreak"},
                                            {
                                                "text": "Если вынужденный обмен в NDC со статусом сегмента УН недоступен – вы можете присылать запросы на ВО на почту а/к.",
                                                "type": "text",
                                                "marks": [{"type": "strong"}],
                                            },
                                            {"type": "hardBreak"},
                                            {"type": "hardBreak"},
                                            {"text": "Для NDC:", "type": "text", "marks": [{"type": "underline"}]},
                                            {"type": "hardBreak"},
                                            {
                                                "text": "Если пассажир воспользовался рейсом, по которому были изменения, то по другим сегментам нельзя ВО (если по ним нет изменений)",
                                                "type": "text",
                                                "marks": [{"type": "strong"}],
                                            },
                                        ],
                                    },
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {"text": "В брони с сегментом в статусе ", "type": "text", "marks": [{"type": "underline"}]},
                                            {"text": "UN", "type": "text", "marks": [{"type": "underline"}, {"type": "strong"}]},
                                            {"text": " можно проводить вынужденный обмен", "type": "text", "marks": [{"type": "underline"}]},
                                        ],
                                    },
                                    {
                                        "type": "panel",
                                        "attrs": {"panelType": "info"},
                                        "content": [
                                            {
                                                "type": "paragraph",
                                                "content": [
                                                    {
                                                        "text": "В брони со снятыми местами обмен не разрешается",
                                                        "type": "text",
                                                        "marks": [{"type": "strong"}],
                                                    },
                                                    {
                                                        "text": ", в этом случае необходимо проводить вынужденный возврат.",
                                                        "type": "text",
                                                    },
                                                ],
                                            }
                                        ],
                                    },
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 1,
                                    "colwidth": [122],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "Период обмена", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [608],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "Допускается менять дату в пределах ±7 дней от оригинальной даты вылета.", "type": "text"}],
                                    }
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 1,
                                    "colwidth": [122],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "RBD", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [608],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {"text": "При ВО можно брать места в оригинальном классе бронирования или выше (понижение класса не предусмотрено). Класс F для ВО брать запрещено.", "type": "text"}
                                        ],
                                    }
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableHeader",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-background-accent-gray-subtlest,#f1f2f4)",
                                    "rowspan": 2,
                                    "colwidth": [122],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [{"text": "Рерутинг", "type": "text", "marks": [{"type": "strong"}]}],
                                    }
                                ],
                            },
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [608],
                                },
                                "content": [
                                    {"type": "paragraph", "content": [{"text": "Не допускается изменение маршрута, если это не оговорено перевозчиком (например, в рассылке). ", "type": "text"}]}
                                ],
                            },
                        ],
                    },
                    {
                        "type": "tableRow",
                        "content": [
                            {
                                "type": "tableCell",
                                "attrs": {
                                    "colspan": 1,
                                    "background": "var(--ds-surface,#fff)",
                                    "rowspan": 1,
                                    "colwidth": [608],
                                },
                                "content": [
                                    {
                                        "type": "paragraph",
                                        "content": [
                                            {"text": "Можно вынужденно менять аэропорт вылета/ прибытия в рамках одного", "type": "text"},
                                            {"type": "hardBreak"},
                                            {"text": "города.", "type": "text"},
                                        ],
                                    }
                                ],
                            }
                        ],
                    },
                ],
            },
        ],
    }


def main() -> None:
    prefix = json.loads(TARGET_PREFIX_JSON)
    suffix = json.loads(TARGET_SUFFIX_JSON)
    doc: dict[str, Any] = {
        "type": "doc",
        "content": prefix
        + [
            forced_return_expand(),
            voluntary_exchange_expand(),
            forced_exchange_expand(),
        ]
        + suffix,
    }
    print(json.dumps(doc, ensure_ascii=False))


if __name__ == "__main__":
    main()
