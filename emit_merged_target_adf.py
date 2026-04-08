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
    note = {
        "type": "panel",
        "attrs": {"panelType": "note"},
        "content": [
            P(T("Нельзя делать ручной обмен", [{"type": "strong"}]), T(", применяем "), T("ПОД.", [{"type": "strong"}])),
            P(
                T(
                    "Применение ручной маски при обмене или возврате авиабилетов/ЭМД при отсутствии оснований для ее применения: 5000 руб за каждый авиабилет/ЭМД. Согласование ручной маски — ",
                ),
                mail("gds@flypobeda.ru"),
            ),
        ],
    }
    tbl = table_2col(
        [
            (
                "Неявка",
                [P(T("Неявка — окончание регистрации; как правило, 40 минут до вылета."))],
            ),
            (
                "Штраф",
                [
                    P(T("Штраф за каждый изменяемый сегмент.")),
                    P(
                        T(
                            "Обмен только при подтверждённых сегментах. Если места сняты — обмен запрещён.",
                            [{"type": "strong"}],
                        ),
                    ),
                ],
            ),
            (
                "ЭМД",
                [
                    P(
                        T(
                            "Сначала добровольный обмен билета, затем вынужденный обмен связанного ЭМД. Если место на новом рейсе занято — вынужденный возврат услуги «Выбор места». Информация в Истоке и ИА/ДР.",
                            [{"type": "strong"}],
                        ),
                    ),
                ],
            ),
            (
                "Частично исп.",
                [
                    P(
                        T(
                            "Добровольный обмен частично использованного билета в Сирене и NDC — не позднее 24 ч до вылета по возвращаемому сегменту."
                        )
                    ),
                ],
            ),
            (
                "Тариф и таксы",
                [
                    P(
                        T("Одинаковый тариф, но ниже эквивалент — класс выше. RBD ниже при более высоком тарифе на каждом участке — обмен возможен. Тикет: "),
                        link("https://aviasales.freshdesk.com/a/tickets/2232336", "#2232336"),
                        T("."),
                    ),
                ],
            ),
            (
                "Рерутинг",
                [
                    P(
                        T(
                            "Смена маршрута по «Максимуму»: штраф за обмен + разница тарифа. МВЛ↔ВВЛ — новый тариф ВВЛ не ниже рублёвого эквивалента. Можно менять число сегментов, RT→OW; новый тариф ≥ старого."
                        )
                    ),
                ],
            ),
            (
                "Специфика",
                [
                    P(
                        T("С 30.10.25: YR→SA, коды тарифа с суффиксом AG. Для билетов до 30.10.25 автоматический ДО может ломаться — "),
                        T("только в случаях из телеграммы", [{"type": "strong"}, {"type": "underline"}]),
                        T(" ручной обмен (ПОРФ) с комментарием и ссылкой на телеграмму."),
                    ),
                ],
            ),
        ]
    )
    return expand("Добровольный обмен", [note, tbl])


def forced_exchange_expand() -> dict[str, Any]:
    note = {
        "type": "panel",
        "attrs": {"panelType": "note"},
        "content": [
            P(T("Нельзя делать ручной обмен", [{"type": "strong"}]), T(", применяем "), T("ПОВ.", [{"type": "strong"}])),
            P(
                T(
                    "Применение ручной маски при обмене или возврате авиабилетов/ЭМД при отсутствии оснований: 5 000 ₽ за билет/ЭМД. Согласование — ",
                ),
                mail("gds@flypobeda.ru"),
            ),
        ],
    }
    info_void = {
        "type": "panel",
        "attrs": {"panelType": "info"},
        "content": [P(T("VOID EMD доступен до конца суток (не 30 минут, как билет)."))],
    }
    warn = {
        "type": "panel",
        "attrs": {"panelType": "warning"},
        "content": [
            P(
                T("С 1 марта 2026 года признак ВВ в брони при задержке от 30 минут ("),
                link("https://aviasales.freshdesk.com/a/tickets/3256063", "пруф"),
                T(")."),
            ),
        ],
    }
    inner_time_cell: list[dict[str, Any]] = [
        P(
            T("ВО при наличии ВВ на сегментах или нарушенной стыковке ДР/СУ (М1). Один затронутый сегмент — можно трогать и остальные."),
        ),
        P(
            T(
                "М1 + СУ: при изменении/задержке/отмене ДР или СУ — ВО билета. Правила стока оформления; при альтернативе перевозчика — переоформить при согласии клиента."
            )
        ),
        P(
            T(
                "NDC: если ВО при UN недоступен — запрос на ВО на почту а/к. Если пассажир летал на изменённом рейсе — по остальным без изменений ВО нет.",
                [{"type": "strong"}],
            ),
        ),
        P(
            T("В брони со статусом ", [{"type": "underline"}]),
            T("UN", [{"type": "strong"}, {"type": "underline"}]),
            T(" можно проводить вынужденный обмен.", [{"type": "underline"}]),
        ),
        {
            "type": "panel",
            "attrs": {"panelType": "info"},
            "content": [
                P(
                    T("Со снятыми местами обмен не делаем", [{"type": "strong"}]),
                    T(" — только вынужденный возврат."),
                ),
            ],
        },
    ]
    tbl = table_2col(
        [
            ("Неявка", [P(T("Неявка — окончание регистрации; как правило, 40 минут до вылета."))]),
            ("Время переноса", inner_time_cell),
            (
                "Период обмена",
                [P(T("Дата вылета можно менять в пределах ±7 дней от исходной."))],
            ),
            (
                "RBD",
                [
                    P(
                        T(
                            "Класс как в билете или выше; понижение не предусмотрено. Класс F для ВО не брать."
                        )
                    ),
                ],
            ),
            (
                "Рерутинг",
                [
                    P(T("Маршрут не менять, если перевозчик прямо не разрешил (рассылка и т. п.).")),
                    P(T("Можно менять аэропорт вылета/прилёта в рамках одного города.")),
                ],
            ),
        ]
    )
    return expand("Вынужденный обмен", [note, info_void, warn, tbl])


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
