"""Build the StockNet text + price asset (``src/ibalab/data/assets/stocknet_text.parquet``).

StockNet (Xu and Cohen, ACL 2018; MIT licence) has daily prices and tweets for 88 large US stocks. Tweets exist
for 2014-2015 only, so the asset covers those two years. For every stock and trading day d it holds:

- the target: the stock's movement on day d (close d / close d-1 - 1); the classification task follows the
  paper and drops the small moves between -0.5% and +0.55%;
- price features known at the close of day d-1 (momentum, volatility, volume, the equal-weighted market);
- tweet features from days d-5 ... d-1: the number of tweets, FinBERT sentiment (share positive / negative),
  and two text embeddings averaged over those tweets, each reduced to 16 principal components fitted on tweets
  before the paper's test period (1 October 2015) only:
    * ``finbert``: ProsusAI/finbert (finance-domain BERT), mean of the last hidden layer;
    * ``bge``: BAAI/bge-small-en-v1.5 (general sentence embedder, 2023), CLS vector, normalised.

    python scripts/build_stocknet.py            # needs torch, transformers; ~20 min on 2 CPU cores
"""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

URL = "https://huggingface.co/datasets/nomnomshark41/stocknet-dataset/resolve/main/train.parquet"
OUT = Path(__file__).resolve().parents[1] / "src" / "ibalab" / "data" / "assets" / "stocknet_text.parquet"
CACHE = Path(os.environ.get("IBALAB_CACHE", Path.home() / ".cache" / "ibalab"))
START, END, TEST_START = "2014-01-01", "2016-01-01", "2015-10-01"
WINDOW = 5  # days of tweets before the target day
N_PC = 16


def download() -> pd.DataFrame:
    path = CACHE / "stocknet.parquet"
    if not path.exists():
        import urllib.request

        CACHE.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(URL, path)
    return pd.read_parquet(path)


def embed(texts: list[str], model_name: str, kind: str, batch: int = 64) -> tuple[np.ndarray, np.ndarray | None]:
    """Embeddings (and, for FinBERT, sentiment probabilities [positive, negative, neutral])."""
    import torch
    from transformers import AutoModel, AutoModelForSequenceClassification, AutoTokenizer

    torch.set_num_threads(os.cpu_count() or 2)
    tok = AutoTokenizer.from_pretrained(model_name)
    if kind == "finbert":
        model = AutoModelForSequenceClassification.from_pretrained(model_name, output_hidden_states=True).eval()
        labels = [model.config.id2label[i].lower() for i in range(model.config.num_labels)]
        order = [labels.index(x) for x in ("positive", "negative", "neutral")]
    else:
        model = AutoModel.from_pretrained(model_name).eval()
    embs, probs = [], []
    t0 = time.time()
    with torch.inference_mode():
        for i in range(0, len(texts), batch):
            enc = tok(texts[i : i + batch], padding=True, truncation=True, max_length=64, return_tensors="pt")
            out = model(**enc)
            if kind == "finbert":
                h = out.hidden_states[-1]
                m = enc["attention_mask"].unsqueeze(-1).float()
                embs.append(((h * m).sum(1) / m.sum(1)).numpy())
                probs.append(torch.softmax(out.logits, -1).numpy()[:, order])
            else:
                e = out.last_hidden_state[:, 0]
                embs.append(torch.nn.functional.normalize(e, dim=-1).numpy())
            if i % (batch * 100) == 0:
                print(f"  {model_name}: {i + batch}/{len(texts)} in {time.time() - t0:.0f}s", flush=True)
    return np.vstack(embs).astype(np.float32), (np.vstack(probs).astype(np.float32) if probs else None)


def main() -> None:
    raw = download()
    raw = (
        raw[(raw.date >= "2013-11-01") & (raw.date < END)].sort_values(["stock_symbol", "date"]).reset_index(drop=True)
    )
    g = raw.groupby("stock_symbol", sort=False)
    r = raw["movement_percent"]
    prev = g["movement_percent"].shift(1)  # known at the close of d-1
    f = pd.DataFrame({"symbol": raw.stock_symbol, "sector": raw.sector, "date": raw.date, "move": r})
    f["ret_1d"] = prev
    f["ret_5d"] = g["movement_percent"].transform(lambda x: x.shift(1).rolling(5).sum())
    f["ret_20d"] = g["movement_percent"].transform(lambda x: x.shift(1).rolling(20).sum())
    f["vol_5d"] = g["movement_percent"].transform(lambda x: x.shift(1).rolling(5).std())
    f["vol_20d"] = g["movement_percent"].transform(lambda x: x.shift(1).rolling(20).std())
    f["abs_ret_1d"] = prev.abs()
    logv = np.log1p(raw["volume"])
    f["volume_vs_20d"] = logv.groupby(raw.stock_symbol).transform(lambda x: x.shift(1) - x.shift(1).rolling(20).mean())
    mkt = raw.groupby("date")["movement_percent"].mean().rename("mkt")
    mk = pd.DataFrame({"mkt": mkt})
    mk["market_ret_1d"] = mk["mkt"].shift(1)
    mk["market_vol_20d"] = mk["mkt"].shift(1).rolling(20).std()
    f = f.merge(mk[["market_ret_1d", "market_vol_20d"]], left_on="date", right_index=True, how="left")

    # ---- tweets: one row per tweet, embedded once
    tw = raw[["stock_symbol", "date", "tweets"]].explode("tweets").dropna(subset=["tweets"])
    tw = tw[tw.date >= START].reset_index(drop=True)
    texts = tw["tweets"].astype(str).tolist()
    print(f"{len(texts)} tweets", flush=True)
    e_fin, p_fin = embed(texts, "ProsusAI/finbert", "finbert")
    e_bge, _ = embed(texts, "BAAI/bge-small-en-v1.5", "bge")
    before_test = (tw.date < TEST_START).to_numpy()

    def reduce(E: np.ndarray, name: str) -> pd.DataFrame:
        from sklearn.decomposition import PCA

        pca = PCA(N_PC, random_state=0).fit(E[before_test])
        print(f"  {name}: {N_PC} components explain {pca.explained_variance_ratio_.sum():.2f}", flush=True)
        return pd.DataFrame(pca.transform(E), columns=[f"{name}_{i}" for i in range(N_PC)])

    per_tweet = pd.concat(
        [
            tw[["stock_symbol", "date"]],
            reduce(e_fin, "emb_finbert"),
            reduce(e_bge, "emb_bge"),
            pd.DataFrame(p_fin, columns=["p_pos", "p_neg", "p_neu"]),
        ],
        axis=1,
    )
    sums = per_tweet.groupby(["stock_symbol", "date"]).sum()
    sums["n"] = per_tweet.groupby(["stock_symbol", "date"]).size()
    # align to every stock-day, then sum the previous WINDOW trading days (d-5 ... d-1)
    idx = pd.MultiIndex.from_frame(raw[["stock_symbol", "date"]])
    sums = sums.reindex(idx).fillna(0.0)
    win = sums.groupby(level=0).transform(lambda x: x.shift(1).rolling(WINDOW, min_periods=1).sum())
    n = win["n"].to_numpy()
    feat = pd.DataFrame(index=sums.index)
    feat["tweets_5d"] = np.log1p(n)
    feat["tweets_1d"] = np.log1p(sums.groupby(level=0)["n"].shift(1).fillna(0).to_numpy())
    with np.errstate(invalid="ignore", divide="ignore"):
        feat["share_positive"] = np.where(n > 0, win["p_pos"] / n, np.nan)
        feat["share_negative"] = np.where(n > 0, win["p_neg"] / n, np.nan)
        for c in [c for c in win.columns if c.startswith("emb_")]:
            feat[c] = np.where(n > 0, win[c] / n, 0.0)
    f = pd.concat([f.reset_index(drop=True), feat.reset_index(drop=True)], axis=1)
    f = f[(f.date >= START) & (f.date < END)].dropna(subset=["ret_20d", "vol_20d", "market_vol_20d"])
    f = f.sort_values(["date", "symbol"]).reset_index(drop=True)
    emb_cols = [c for c in f.columns if c.startswith("emb_")]
    f[emb_cols] = f[emb_cols].astype(np.float32)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    f.to_parquet(OUT, index=False)
    print(f"wrote {OUT} {f.shape} {OUT.stat().st_size / 1e6:.1f} MB", flush=True)


if __name__ == "__main__":
    sys.exit(main())
