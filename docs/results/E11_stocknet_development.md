# E11_stocknet (development)

Finance with text: do tweets, read by a finance-domain model (FinBERT) or a general sentence embedder (BGE-small, 2023), help IBA formulas forecast stocks? StockNet (88 US stocks, 2014-2015): whether a stock closes up or down (moves under 0.5% left out, as in the paper) and the size of tomorrow's move, from prices up to yesterday and the last five days' tweets. Development splits only (before the paper's test period).

## stocknet_size — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| prices_only | 0.0099 |  | 1 | 6.5 | 0 |
| prices_tweet_stats | 0.0099 |  | 1 | 9.8 | 0 |
| finbert_prototypes | 0.0099 |  | 1 | 11.8 | 1 |
| bge_prototypes | 0.0099 |  | 1 | 11.8 | 1 |
| both_prototypes | 0.0099 |  | 1 | 13.8 | 2 |
| finbert_probe | 0.0099 |  | 1 | 10.8 | 1 |
| raw_linear_prices | 0.0098 |  | 1 |  | 0 |
| raw_linear_all | 0.0098 |  | 1 |  | 0 |
| raw_lightgbm_prices | 0.0101 |  | 1 |  | 1 |
| raw_lightgbm_all | 0.0100 |  | 1 |  | 4 |
| both_prototypes_abc | 0.0099 | 0.0000 | 3 | 4.2 | 8 |

## stocknet_up — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| prices_only | 0.7020 |  | 1 | 6.8 | 0 |
| prices_tweet_stats | 0.7019 |  | 1 | 10.0 | 0 |
| finbert_prototypes | 0.7018 |  | 1 | 11.0 | 1 |
| bge_prototypes | 0.7021 |  | 1 | 11.0 | 1 |
| both_prototypes | 0.7021 |  | 1 | 12.0 | 1 |
| finbert_probe | 0.7021 |  | 1 | 11.0 | 0 |
| raw_linear_prices | 0.7094 |  | 1 |  | 0 |
| raw_linear_all | 0.7120 |  | 1 |  | 0 |
| raw_lightgbm_prices | 0.7714 |  | 1 |  | 1 |
| raw_lightgbm_all | 0.7602 |  | 1 |  | 3 |
| both_prototypes_abc | 0.6970 | 0.0005 | 3 | 1.3 | 14 |

## Paired comparison against `prices_only` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| stocknet_size | bge_prototypes | 26484 | -0.00000 | -0.06 | [-0.00000, +0.00000] | 0.340 | 0.877 |
| stocknet_size | both_prototypes | 26484 | -0.00000 | -0.06 | [-0.00000, +0.00000] | 0.327 | 0.873 |
| stocknet_size | both_prototypes_abc | 26484 | -0.00000 | -0.17 | [-0.00000, +0.00000] | 0.622 | 0.660 |
| stocknet_size | finbert_probe | 26484 | -0.00000 | -0.00 | [-0.00000, +0.00000] | 0.960 | 0.944 |
| stocknet_size | finbert_prototypes | 26484 | +0.00000 | +0.05 | [-0.00000, +0.00000] | 0.255 | 0.732 |
| stocknet_size | prices_tweet_stats | 26484 | +0.00000 | +0.04 | [-0.00000, +0.00000] | 0.319 | 0.764 |
| stocknet_size | raw_lightgbm_all | 26484 | +0.00000 | +2.90 | [+0.00000, +0.00000] | 0.000 | 0.145 |
| stocknet_size | raw_lightgbm_prices | 26484 | +0.00000 | +5.13 | [+0.00000, +0.00001] | 0.000 | 0.063 |
| stocknet_size | raw_linear_all | 26484 | -0.00000 | -1.28 | [-0.00000, -0.00000] | 0.000 | 0.183 |
| stocknet_size | raw_linear_prices | 26484 | -0.00000 | -1.22 | [-0.00000, -0.00000] | 0.000 | 0.107 |
| stocknet_up | bge_prototypes | 16019 | +0.00004 | +0.01 | [-0.00061, +0.00064] | 0.900 | 0.903 |
| stocknet_up | both_prototypes | 16019 | +0.00004 | +0.01 | [-0.00063, +0.00065] | 0.887 | 0.917 |
| stocknet_up | both_prototypes_abc | 16019 | -0.00508 | -0.72 | [-0.01081, +0.00105] | 0.106 | 0.578 |
| stocknet_up | finbert_probe | 16019 | +0.00007 | +0.01 | [-0.00043, +0.00057] | 0.785 | 0.845 |
| stocknet_up | finbert_prototypes | 16019 | -0.00020 | -0.03 | [-0.00069, +0.00028] | 0.403 | 0.639 |
| stocknet_up | prices_tweet_stats | 16019 | -0.00016 | -0.02 | [-0.00060, +0.00025] | 0.435 | 0.431 |
| stocknet_up | raw_lightgbm_all | 16019 | +0.05812 | +8.28 | [+0.03482, +0.08072] | 0.000 | 0.000 |
| stocknet_up | raw_lightgbm_prices | 16019 | +0.06937 | +9.88 | [+0.04330, +0.09393] | 0.000 | 0.003 |
| stocknet_up | raw_linear_all | 16019 | +0.00999 | +1.42 | [+0.00405, +0.01625] | 0.001 | 0.432 |
| stocknet_up | raw_linear_prices | 16019 | +0.00734 | +1.05 | [+0.00192, +0.01305] | 0.011 | 0.556 |

## Formulas of `both_prototypes` (final split)

**stocknet_size**

| group | formula | coefficient |
|---|---|---|
| momentum | ret_5d NOT high AND ret_20d NOT high | +0.001 |
| volatility | vol_5d high AND vol_20d high | +0.002 |
| volume | volume_vs_20d high | +0.001 |
| market | market_vol_20d high | +0.000 |
| calendar | weekday high | +0.000 |
| attention | tweets_1d high AND tweets_5d NOT high | +0.000 |
| sentiment | share_positive high AND share_negative high | -0.000 |
| emb:tweets_finbert | emb:tweets_finbert:like_prototype_3 high AND emb:tweets_finbert:like_prototype_1 NOT high | -0.000 |
| emb:tweets_bge | emb:tweets_bge:like_prototype_2 NOT high AND emb:tweets_bge:like_prototype_3 NOT high | +0.000 |

**stocknet_up**

| group | formula | coefficient |
|---|---|---|
| momentum | ret_1d NOT high AND ret_20d NOT high | +0.053 |
| volatility | abs_ret_1d NOT high | +0.093 |
| volume | volume_vs_20d high | +0.034 |
| market | market_vol_20d high AND market_ret_1d NOT high | +0.161 |
| calendar | weekday high | +0.029 |
| attention | tweets_1d high AND tweets_5d high | +0.038 |
| sentiment | share_negative high AND share_positive NOT high | -0.003 |
| emb:tweets_finbert | emb:tweets_finbert:like_prototype_1 NOT high | +0.005 |
| emb:tweets_bge | emb:tweets_bge:like_prototype_4 high | +0.027 |
