# Daily Grand Predictor

Picks numbers for the next Daily Grand draw, publishes them on a [dashboard](https://daily-grand-predictor.vercel.app), and keeps an honest score against random guessing.

Daily Grand is a fair, independent draw. Nothing here improves the odds of winning; the picks are for fun.

## How a pick is made

Each number from 1 to 49 gets a weight: the number of times it came up in the last 50 draws, plus one. Five numbers are then drawn at random, with higher weights more likely. The Grand Number (1 to 7) is picked the same way.

The randomness comes from the draw date, so the same date and draw history always give the same pick. Once a pick is saved for a date, it is never replaced.

Before this, picks came from a machine-learning model whose numbers barely changed. That model is still in `dg_runner.ipynb`. Its saved picks stay in the history and are scored separately.

## How the daily run works

`.github/workflows/pipeline.yml` runs every day at 11:30 UTC:

1. `scripts/scrape.py` fetches new draws into `daily_grand_results.csv`. It fails if the newest draw is more than 8 days old.
2. `scripts/stats.py` counts hot and cold numbers and pairs.
3. If there was a new draw, `scripts/predict.py` makes the next pick and updates the scorecard, and `scripts/backfill.py` fills in picks for any recent draws that were missed.
4. The updated data is committed, and Vercel publishes `docs/`.
5. If there was a new draw, `scripts/notify.py` emails the new pick.

To run it by hand, open the workflow in the Actions tab and choose **Run workflow**. Tick **force** to redo the picks step without a new draw.

The email step needs the repository secrets `GMAIL_ADDRESS`, `GMAIL_APP_PASSWORD` and `NOTIFY_EMAIL`, and the repository variable `DASHBOARD_URL`.

## Run it yourself

```sh
pip install -r scripts/requirements.txt
python scripts/predict.py
python -m http.server -d docs    # then open http://localhost:8000
```

`predict.py` updates `future_draws.csv` and the files in `docs/data/`.

To run the tests:

```sh
pip install pytest
python -m pytest
```

## Files

| Path | What it holds |
|---|---|
| `daily_grand_results.csv` | Every draw since October 2016 |
| `future_draws.csv` | Every saved pick. A blank or missing `method` means the old model made it |
| `docs/` | The dashboard, in English and French |
| `*.ipynb` | The original notebooks, which the daily run doesn't use. They need extra packages such as scikit-learn |
