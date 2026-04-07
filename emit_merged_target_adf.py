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
    note = {
        "type": "panel",
        "attrs": {"panelType": "note"},
        "content": [
            P(T("Нельзя делать ручной возврат", [{"type": "strong"}]), T(", применяем "), T("АПВ.", [{"type": "strong"}])),
            P(
                T(
                    "Применение ручной маски при обмене или возврате авиабилетов/ЭМД при отсутствии оснований для ее применения: 5000 руб за каждый авиабилет/ЭМД. Если требуется использование ручной макси (автоматически не проходит), то это нужно согласовать с ",
                ),
                mail("gds@flypobeda.ru"),
            ),
            P(
                T("При возврате в NDC Победа EMD, оформленные в а/к, автоматически возвращаются и сумма уходит пассажирам на карту оплаты."),
            ),
        ],
    }
    warn = {
        "type": "panel",
        "attrs": {"panelType": "warning"},
        "content": [
            P(
                T("С 1 марта 2026 года признак ВВ появляется в брони при задержке от 30 минут ("),
                link("https://aviasales.freshdesk.com/a/tickets/3256063", "пруф"),
                T(")."),
            ),
        ],
    }
    tbl = table_2col(
        [
            (
                "Неявка",
                [
                    P(T("Неявка — окончание регистрации; как правило, это 40 минут до вылета.")),
                    P(
                        T("Сроки вынужденного отказа (п. 8.1–8.4 "),
                        link("https://www.flypobeda.ru/information/transport-regulations", "Правил"),
                        T("): до окончания регистрации; при задержке — до фактического отправления."),
                    ),
                    P(
                        T(
                            "Если допущена неявка, возврат агентом — только с посадочным/справкой о задержке; иначе — претензионное обращение клиента."
                        )
                    ),
                ],
            ),
            (
                "Изм. расп.",
                [
                    P(
                        T("До 28.02.2026: ВВ при отмене/изменении времени — только при признаке ВВ на сегменте или при нарушенной стыковке ДР/СУ (М1). Места снять до вылета."),
                    ),
                    P(
                        T("NDC: при ВВ на сегменте — полный возврат при снятых местах до окончания регистрации. Примеры: "),
                        link("https://aviasales.freshdesk.com/a/tickets/2595041"),
                        T(" "),
                        link("https://aviasales.freshdesk.com/a/tickets/2619127", "комментарий а/к"),
                        T(". Обратный перелёт: "),
                        link("https://aviasales.freshdesk.com/a/tickets/2348869"),
                        T("."),
                    ),
                    P(
                        T("С 01.03.2026: задержка более 30 минут от времени в билете — основание для ВВ (см. перечень в источнике)."),
                    ),
                    P(
                        T(
                            "Если пассажир полетел на изменённом рейсе — по остальным сегментам без изменений ВВ нет. Разные билеты — отдельные договоры: ВВ по одному не тянет ВВ/ВО по другому.",
                            [{"type": "strong"}],
                        ),
                    ),
                ],
            ),
            (
                "ВВ по мед.",
                [
                    P(
                        T("Документы на согласование ВВ по мед. — в течение 90 дней с даты вылета. Ящик "),
                        T(
                            "gdsmedrefund@flypobeda.ru",
                            [
                                {"type": "strong"},
                                {"type": "link", "attrs": {"href": "mailto:gdsmedrefund@flypobeda.ru"}},
                            ],
                        ),
                        T(". Требования: "),
                        inline_card("https://aviasales.atlassian.net/wiki/spaces/SUP/pages/4893999194"),
                    ),
                    P(
                        T(
                            "Агент снимает места до вылета и создаёт запрос в TCH-коннект с документами по правилам перевозчика."
                        )
                    ),
                ],
            ),
            (
                "ВВ по смерти / виза",
                [
                    P(
                        T(
                            "Смерть родственника: запрос в TCH со свидетельством и документами родства. Смерть пассажира — наследникам по нотариально заверенным документам и сумме билета/услуг."
                        )
                    ),
                    P(T("ВВ по отказу в визе не рассматривают.")),
                ],
            ),
            (
                "Дубль / специфика",
                [
                    P(
                        T(
                            "Не запрашиваем ВВ сами и не направляем пассажира в а/к за дублем — ADM 5000 ₽ за дубликат.",
                            [{"type": "strong"}],
                        ),
                    ),
                    P(
                        T(
                            "ВВ переписанных через а/к — через а/к. Добровольные переписки — с удержанием SA. Для сохранения 2-го перелёта — ремарка; при сжатых сроках — запрос в а/к. NDC: снятие мест в Сирене только в исключительных случаях."
                        )
                    ),
                ],
            ),
        ]
    )
    return expand("Вынужденный возврат", [note, warn, tbl])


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
