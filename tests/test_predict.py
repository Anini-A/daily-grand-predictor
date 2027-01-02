"""Run with: python -m pytest"""
import sys
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import predict

DRAWS = pd.read_csv(predict.CSV_PATH).sort_values(by=["year", "month", "day"]).reset_index(drop=True)


def draws(*rows):
    """rows: (ISO date, five main numbers, grand number)"""
    return pd.DataFrame([
        dict(zip(["year", "month", "day"], map(int, d.split("-")))) | dict(zip(predict.NUMBER_COLS, [*main, g]))
        for d, main, g in rows
    ])


@pytest.fixture
def picks_file(tmp_path, monkeypatch):
    path = tmp_path / "future_draws.csv"
    monkeypatch.setattr(predict, "FUTURE_PATH", path)
    return path


def many_picks(n=200):
    start = datetime(2030, 1, 1)
    return [predict.make_pick(DRAWS, start + timedelta(days=i)) for i in range(n)]


def test_picks_are_valid():
    for *main, grand in many_picks():
        assert len(set(main)) == 5
        assert main == sorted(main)
        assert all(1 <= n <= 49 for n in main)
        assert 1 <= grand <= 7


def test_picks_are_repeatable():
    day = datetime(2030, 1, 3)
    assert predict.make_pick(DRAWS, day) == predict.make_pick(DRAWS.copy(), day)


def test_picks_vary_between_draws():
    assert len({tuple(p[:5]) for p in many_picks()}) >= 195


def test_picks_ignore_the_draw_being_picked_and_later_ones():
    day, idx = datetime(2026, 1, 1), 900
    assert predict.make_pick(DRAWS, day, target_idx=idx) == predict.make_pick(DRAWS.iloc[:idx], day)


def test_picks_lean_towards_hot_numbers():
    weights = {n: 10 if n <= 5 else 1 for n in range(1, 50)}
    picked = [n for i in range(500) for n in predict.weighted_sample(weights, 5, f"seed{i}")]
    hot_share = sum(n <= 5 for n in picked) / len(picked)
    assert hot_share > 0.35  # an even draw would give about 0.10


def test_hot_weights_count_appearances_plus_one():
    assert predict.hot_weights([[1, 2], [2, 3]], 4) == {1: 2, 2: 3, 3: 2, 4: 1}


@pytest.mark.parametrize("last, expected", [
    ("2026-12-28", "2026-12-31"),  # Monday -> Thursday
    ("2026-12-31", "2027-01-04"),  # Thursday -> Monday, across a year end
    ("2026-12-29", "2026-12-31"),  # holiday-shifted Tuesday -> Thursday
    ("2026-12-30", "2026-12-31"),  # holiday-shifted Wednesday -> Thursday
])
def test_next_draw_is_a_monday_or_thursday(last, expected):
    df = draws((last, [1, 2, 3, 4, 5], 1))
    assert predict.next_target_date(df) == datetime.fromisoformat(expected)


def test_a_published_pick_is_never_replaced(picks_file):
    picks_file.write_text("Next Draw Date,dn_1,dn_2,dn_3,dn_4,dn_5,grand_number\n2027-01-04,8,17,25,33,42,4\n")
    before = picks_file.read_text()
    result = predict.save_prediction(datetime(2027, 1, 4), [1, 2, 3, 4, 5, 6])
    assert result == ([8, 17, 25, 33, 42, 4], "ensemble", False)
    assert picks_file.read_text() == before


def test_scorecard_keeps_methods_separate(picks_file):
    # The first save is what adds the "method" column to an older file.
    picks_file.write_text("Next Draw Date,dn_1,dn_2,dn_3,dn_4,dn_5,grand_number\n2027-01-04,8,17,25,33,42,4\n")
    predict.save_prediction(datetime(2027, 1, 7), [1, 2, 3, 4, 5, 6])
    df = draws(
        ("2027-01-04", [8, 17, 30, 31, 32], 1),
        ("2027-01-07", [1, 2, 3, 40, 41], 6),
    )
    hot, old = predict.run_audit(df)["methods"]
    assert (hot["method"], hot["draws_audited"], hot["model_avg_match"], hot["grand_hits"]) == ("hot", 1, 3.0, 1)
    assert hot["verdict_key"] == "early"  # one lucky draw is not a verdict
    assert (old["method"], old["draws_audited"], old["model_avg_match"], old["grand_hits"]) == ("ensemble", 1, 2.0, 0)


def test_scorecard_before_any_hot_pick_is_scored(picks_file):
    picks_file.write_text("Next Draw Date,dn_1,dn_2,dn_3,dn_4,dn_5,grand_number\n2027-01-04,8,17,25,33,42,4\n")
    audit = predict.run_audit(draws(("2027-01-04", [8, 17, 30, 31, 32], 1)))
    assert audit["methods"][0] == {"method": "hot", "draws_audited": 0}
