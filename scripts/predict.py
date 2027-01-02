"""Pick numbers for the next Daily Grand draw, score past picks against a random
baseline, and write JSON for the dashboard.

Each pick is a weighted random draw that leans towards "hot" numbers: the more
often a number came up in the last HOT_WINDOW draws, the likelier it is to be
picked. Daily Grand is a fair draw, so this changes how varied the picks are,
not the odds of winning. The earlier machine-learning model lives on in
dg_runner.ipynb; its saved picks are still scored, separately from the new ones.
"""
import hashlib
import json
from datetime import datetime, timedelta, timezone
from math import comb, log
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "daily_grand_results.csv"
FUTURE_PATH = ROOT / "future_draws.csv"
DOCS_DATA = ROOT / "docs" / "data"

NUMBER_COLS = ["dn_1", "dn_2", "dn_3", "dn_4", "dn_5", "grand_number"]
MAIN_COLS = ["dn_1", "dn_2", "dn_3", "dn_4", "dn_5"]

HOT_WINDOW = 50  # how many recent draws decide which numbers are "hot"
METHOD_HOT = "hot"
METHOD_ENSEMBLE = "ensemble"  # the retired ML model; saved rows with no method are its picks

RNG = np.random.default_rng(2026)
N_BASELINE_TICKETS = 1000
CHANCE_EXPECTATION = sum(k * comb(5, k) * comb(44, 5 - k) / comb(49, 5) for k in range(6))  # 0.5102
MIN_DRAWS_FOR_VERDICT = 30  # below this, one good or bad draw swings z too much to read
PER_DRAW_STD = 0.6577  # hypergeometric std of matches for one draw


def hot_weights(values, highest):
    """Weight for each number 1..highest: times drawn in `values`, plus one so
    that a number missing from the window can still be picked."""
    counts = np.bincount(np.asarray(values, dtype=int).ravel(), minlength=highest + 1)
    return {n: int(counts[n]) + 1 for n in range(1, highest + 1)}


def weighted_sample(weights, k, seed):
    """Draw k distinct numbers, likelier ones having larger weights.

    The randomness comes from hashing the seed, not from a library generator,
    so a given seed and history give the same pick on any machine or version.
    (Efraimidis-Spirakis sampling: keep the k largest log(u) / weight.)
    """
    def key(n):
        digest = hashlib.sha256(f"{seed}:{n}".encode()).digest()
        u = (int.from_bytes(digest[:8], "big") + 1) / (2**64 + 1)
        return log(u) / weights[n]

    return sorted(sorted(weights, key=key, reverse=True)[:k])


def make_pick(df, target_date, target_idx=None):
    """Pick [five main numbers..., grand number] for target_date, using only the
    draws strictly before target_idx (default: every draw on record)."""
    if target_idx is None:
        target_idx = len(df)
    recent = df.iloc[max(0, target_idx - HOT_WINDOW):target_idx]
    day = target_date.strftime("%Y-%m-%d")
    main_numbers = weighted_sample(hot_weights(recent[MAIN_COLS].values, 49), 5, f"{day}:main")
    grand = weighted_sample(hot_weights(recent["grand_number"].values, 7), 1, f"{day}:grand")
    return main_numbers + grand


def next_target_date(df):
    """The first Monday or Thursday after the newest draw on record."""
    last_row = df.iloc[-1]
    target = datetime(int(last_row["year"]), int(last_row["month"]), int(last_row["day"])) + timedelta(days=1)
    while target.weekday() not in (0, 3):
        target += timedelta(days=1)
    return target


def load_picks():
    """Saved picks, with a normalised "Date" and a "method" on every row."""
    preds = pd.read_csv(FUTURE_PATH)
    preds["Date"] = pd.to_datetime(preds["Next Draw Date"]).dt.strftime("%Y-%m-%d")
    if "method" not in preds:
        preds["method"] = METHOD_ENSEMBLE
    preds["method"] = preds["method"].fillna(METHOD_ENSEMBLE)
    return preds


def save_prediction(target_date, res):
    """Save a pick unless that date already has one. Returns (pick, method,
    newly_saved) for what is on file: a published pick is never replaced."""
    day = target_date.strftime("%Y-%m-%d")
    new_row = pd.DataFrame([{
        "Next Draw Date": day,
        **dict(zip(NUMBER_COLS, res)),
        "method": METHOD_HOT,
    }])
    if FUTURE_PATH.exists():
        existing = load_picks()
        same_day = existing[existing["Date"] == day]
        if not same_day.empty:
            row = same_day.iloc[0]
            return [int(row[c]) for c in NUMBER_COLS], row["method"], False
        new_row = pd.concat([new_row, existing.drop(columns="Date")])
    new_row.to_csv(FUTURE_PATH, index=False)
    return res, METHOD_HOT, True


def build_recent_draws(df, n=25):
    """All actual draws (most recent n), with a predicted overlay only where
    a pick was saved for that date. Independent of the
    audit's matched-only scoring, so the site's history table always shows
    the latest real draws even if most of them predate automated predictions.
    """
    actuals = df.copy()
    actuals["Date"] = pd.to_datetime(actuals[["year", "month", "day"]]).dt.strftime("%Y-%m-%d")
    actuals = actuals.sort_values("Date", ascending=False).head(n)

    preds_by_date = {}
    if FUTURE_PATH.exists():
        preds = load_picks()
        preds_by_date = {row["Date"]: row for _, row in preds.iterrows()}

    rows = []
    for _, row in actuals.iterrows():
        date = row["Date"]
        act_main = [int(row[c]) for c in MAIN_COLS]
        act_g = int(row["grand_number"])
        pred = preds_by_date.get(date)
        if pred is not None:
            pre_main = [int(pred[f"dn_{i}"]) for i in range(1, 6)]
            pre_g = int(pred["grand_number"])
            rows.append({
                "date": date, "drawn": act_main, "predicted": pre_main,
                "model_hits": len(set(act_main) & set(pre_main)),
                "grand_predicted": pre_g, "grand_actual": act_g,
                "grand_hit": bool(act_g == pre_g),
            })
        else:
            rows.append({
                "date": date, "drawn": act_main, "predicted": None,
                "model_hits": None, "grand_predicted": None, "grand_actual": act_g,
                "grand_hit": None,
            })
    return rows


def summarise(method, scored):
    """Scorecard for one method, given its rows from run_audit's history."""
    n = len(scored)
    if n == 0:
        return {"method": method, "draws_audited": 0}
    avg = float(np.mean([r["model_hits"] for r in scored]))
    edge = avg - CHANCE_EXPECTATION
    z = edge / (PER_DRAW_STD / np.sqrt(n))
    return {
        "method": method,
        "draws_audited": n,
        "model_avg_match": round(avg, 3),
        "theoretical_chance": round(CHANCE_EXPECTATION, 3),
        "edge_over_chance": round(edge, 3),
        "z_score": round(float(z), 2),
        "grand_hits": sum(r["grand_hit"] for r in scored),
        "grand_hits_chance": round(n / 7, 1),
        "verdict_key": "early" if n < MIN_DRAWS_FOR_VERDICT else "chance" if abs(z) < 2 else "above" if z > 0 else "below",
    }


def run_audit(df):
    """Score saved picks against actual draws and a random baseline, keeping
    each method's results separate."""
    if not FUTURE_PATH.exists():
        return None

    actuals = df.copy()
    actuals["Date"] = pd.to_datetime(actuals[["year", "month", "day"]]).dt.strftime("%Y-%m-%d")
    merged = pd.merge(actuals, load_picks(), on="Date", suffixes=("_act", "_pre"))

    history = []
    for _, row in merged.iterrows():
        act_main = [int(row[f"{c}_act"]) for c in MAIN_COLS]
        pre_main = [int(row[f"{c}_pre"]) for c in MAIN_COLS]
        act_g, pre_g = int(row["grand_number_act"]), int(row["grand_number_pre"])
        matches = len(set(act_main) & set(pre_main))

        sims = np.array([
            len(set(RNG.choice(np.arange(1, 50), 5, replace=False)) & set(act_main))
            for _ in range(N_BASELINE_TICKETS)
        ])
        history.append({
            "date": row["Date"],
            "method": row["method"],
            "drawn": act_main,
            "predicted": pre_main,
            "model_hits": matches,
            "random_baseline": round(float(sims.mean()), 3),
            "beats_pct_random": round(float((sims < matches).mean() * 100), 1),
            "grand_predicted": pre_g,
            "grand_actual": act_g,
            "grand_hit": act_g == pre_g,
        })

    return {
        "methods": [
            summarise(m, [r for r in history if r["method"] == m])
            for m in (METHOD_HOT, METHOD_ENSEMBLE)
        ],
        "history": sorted(history, key=lambda r: r["date"], reverse=True),
    }


def main():
    df = pd.read_csv(CSV_PATH).sort_values(by=["year", "month", "day"]).reset_index(drop=True)

    target_date = next_target_date(df)
    # If a pick for this date was already published, show that one.
    pick, method, saved = save_prediction(target_date, make_pick(df, target_date))

    prediction = {
        "target_date": target_date.strftime("%Y-%m-%d"),
        "numbers": pick[:5],
        "grand_number": pick[5],
        "method": method,
        "generated_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "newly_saved": saved,
    }
    print(f"Pick for {prediction['target_date']} ({method}): {prediction['numbers']} + Grand {prediction['grand_number']}")
    print("Saved to future_draws.csv" if saved else "Already existed in future_draws.csv - not duplicated")

    payload = run_audit(df) or {}
    for m in payload.get("methods", []):
        print(f"Audit ({m['method']}): {m['draws_audited']} draws, avg {m.get('model_avg_match')}/5, z={m.get('z_score')}")

    payload["recent_draws"] = build_recent_draws(df)
    print(f"Recent draws for history table: {len(payload['recent_draws'])} (latest {payload['recent_draws'][0]['date']})")

    DOCS_DATA.mkdir(parents=True, exist_ok=True)
    (DOCS_DATA / "prediction.json").write_text(json.dumps(prediction, indent=2))
    (DOCS_DATA / "audit.json").write_text(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
