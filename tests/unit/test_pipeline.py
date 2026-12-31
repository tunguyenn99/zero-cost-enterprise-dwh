import datetime
import json
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from dwh.consumer import changes
from dwh.generator import CATEGORY_DEMAND, history
from dwh.metrics import render
from dwh.warehouse import stage


def message(key, day=0, op="c"):
    row = {"order_id": key, "order_day": day}
    return SimpleNamespace(
        value=json.dumps({"op": op, "before": row, "after": None if op == "d" else row})
    )


def test_cdc_keeps_last_event_per_key_and_skips_tombstones():
    rows, deletes = changes(
        {
            0: [
                message(1),
                message(1, 1, "u"),
                message(2),
                message(2, op="d"),
                SimpleNamespace(value=None),
            ],
            1: [message(3)],
        }
    )
    assert rows == [
        {"order_id": 1, "order_day": datetime.date(1970, 1, 2)},
        {"order_id": 3, "order_day": datetime.date(1970, 1, 1)},
    ]
    assert deletes == [2]


@pytest.mark.parametrize("pages,count", [([[]], 0), ([[(1,)], []], 0)])
def test_snapshot_rejects_empty_or_incomplete_staging(pages, count):
    source, dest = MagicMock(), MagicMock()
    source.cursor.return_value.__enter__.return_value.fetchmany.side_effect = pages
    dest.fetchone.return_value = (count,)
    with pytest.raises(ValueError):
        stage(source, dest, "orders")
    assert all("staging" in call.args[0] for call in dest.execute.call_args_list)


def test_snapshot_identifiers_are_limited():
    with pytest.raises(ValueError):
        stage(None, None, "payments")


def test_history_is_complete_ordered_and_priced():
    products = {i: (i * 1000, category) for i, category in enumerate(CATEGORY_DEMAND, 1)}
    today = datetime.date(2026, 12, 31)
    rows = history(products, today, days=60, count=500, customers=40)
    days = [row[5] for row in rows]
    assert len(rows) == 500
    assert days == sorted(days)
    assert today - datetime.timedelta(days=60) <= days[0] and days[-1] < today
    for customer, product, qty, amount, status, _ in rows:
        assert 1 <= customer <= 40
        assert amount == products[product][0] * qty
        assert status in ("paid", "cancelled")


def test_metrics_use_prometheus_text_format():
    text = render(
        [("shop_orders", {"layer": "source"}, 7), ("shop_layer_up", {"layer": "gold"}, 0)]
    )
    assert 'shop_orders{layer="source"} 7\n' in text
    assert 'shop_layer_up{layer="gold"} 0\n' in text
