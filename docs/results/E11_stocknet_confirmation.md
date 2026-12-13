# E11_stocknet (confirmation)

Confirmation of E11 on the StockNet paper's test period (1 October - 31 December 2015), never used in development; all variants as in E11, trained on 2014 - September 2015.

## stocknet_size — regression, rmse (lower is better)

| variant | rmse | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| prices_only | 0.0111 |  | 1 | 6.0 | 0 |
| prices_tweet_stats | 0.0111 |  | 1 | 10.0 | 0 |
| finbert_prototypes | 0.0111 |  | 1 | 12.0 | 0 |
| bge_prototypes | 0.0111 |  | 1 | 12.0 | 0 |
| both_prototypes | 0.0111 |  | 1 | 14.0 | 1 |
| finbert_probe | 0.0111 |  | 1 | 11.0 | 0 |
| raw_linear_prices | 0.0110 |  | 1 |  | 0 |
| raw_linear_all | 0.0109 |  | 1 |  | 0 |
| raw_lightgbm_prices | 0.0111 |  | 1 |  | 0 |
| raw_lightgbm_all | 0.0109 |  | 1 |  | 1 |
| both_prototypes_abc | 0.0109 | 0.0000 | 3 | 4.3 | 4 |

## stocknet_up — binary, log_loss (lower is better)

| variant | log_loss | sd over seeds | seeds | literals | seconds |
|---|---|---|---|---|---|
| prices_only | 0.6914 |  | 1 | 6.0 | 0 |
| prices_tweet_stats | 0.6905 |  | 1 | 9.0 | 0 |
| finbert_prototypes | 0.6910 |  | 1 | 10.0 | 1 |
| bge_prototypes | 0.6900 |  | 1 | 10.0 | 1 |
| both_prototypes | 0.6906 |  | 1 | 11.0 | 0 |
| finbert_probe | 0.6906 |  | 1 | 10.0 | 0 |
| raw_linear_prices | 0.6909 |  | 1 |  | 0 |
| raw_linear_all | 0.6898 |  | 1 |  | 0 |
| raw_lightgbm_prices | 0.7898 |  | 1 |  | 0 |
| raw_lightgbm_all | 0.7647 |  | 1 |  | 1 |
| both_prototypes_abc | 0.6939 | 0.0014 | 3 | 0.7 | 5 |

## Paired comparison against `prices_only` (pointwise loss on identical test rows)

Negative = the variant has lower loss than the reference. CI: moving-block bootstrap (95%). DM: Diebold-Mariano with HAC variance. Fold t: Nadeau-Bengio corrected t over splits.

| dataset | variant | n | mean loss diff | rel. % | 95% CI | DM p | fold t p |
|---|---|---|---|---|---|---|---|
| stocknet_size | bge_prototypes | 5568 | -0.00000 | -0.25 | [-0.00000, +0.00000] | 0.104 | – |
| stocknet_size | both_prototypes | 5568 | -0.00000 | -0.25 | [-0.00000, +0.00000] | 0.146 | – |
| stocknet_size | both_prototypes_abc | 5568 | -0.00000 | -2.73 | [-0.00001, -0.00000] | 0.022 | – |
| stocknet_size | finbert_probe | 5568 | -0.00000 | -0.23 | [-0.00000, +0.00000] | 0.097 | – |
| stocknet_size | finbert_prototypes | 5568 | -0.00000 | -0.17 | [-0.00000, +0.00000] | 0.121 | – |
| stocknet_size | prices_tweet_stats | 5568 | -0.00000 | -0.16 | [-0.00000, +0.00000] | 0.066 | – |
| stocknet_size | raw_lightgbm_all | 5568 | -0.00000 | -2.89 | [-0.00001, +0.00000] | 0.088 | – |
| stocknet_size | raw_lightgbm_prices | 5568 | -0.00000 | -0.31 | [-0.00001, +0.00000] | 0.860 | – |
| stocknet_size | raw_linear_all | 5568 | -0.00000 | -2.58 | [-0.00001, -0.00000] | 0.016 | – |
| stocknet_size | raw_linear_prices | 5568 | -0.00000 | -2.50 | [-0.00001, -0.00000] | 0.016 | – |
| stocknet_up | bge_prototypes | 3720 | -0.00136 | -0.20 | [-0.00266, -0.00016] | 0.030 | – |
| stocknet_up | both_prototypes | 3720 | -0.00083 | -0.12 | [-0.00211, +0.00037] | 0.188 | – |
| stocknet_up | both_prototypes_abc | 3720 | +0.00253 | +0.37 | [-0.00122, +0.00671] | 0.221 | – |
| stocknet_up | finbert_probe | 3720 | -0.00082 | -0.12 | [-0.00192, +0.00021] | 0.128 | – |
| stocknet_up | finbert_prototypes | 3720 | -0.00034 | -0.05 | [-0.00142, +0.00063] | 0.519 | – |
| stocknet_up | prices_tweet_stats | 3720 | -0.00092 | -0.13 | [-0.00196, +0.00001] | 0.066 | – |
| stocknet_up | raw_lightgbm_all | 3720 | +0.07334 | +10.61 | [+0.02695, +0.12444] | 0.004 | – |
| stocknet_up | raw_lightgbm_prices | 3720 | +0.09843 | +14.24 | [+0.04338, +0.15549] | 0.001 | – |
| stocknet_up | raw_linear_all | 3720 | -0.00156 | -0.23 | [-0.00411, +0.00129] | 0.250 | – |
| stocknet_up | raw_linear_prices | 3720 | -0.00047 | -0.07 | [-0.00207, +0.00133] | 0.585 | – |

## Formulas of `both_prototypes` (final split)

**stocknet_size**

| group | formula | coefficient |
|---|---|---|
| momentum | ret_20d NOT high | +0.001 |
| volatility | vol_5d high AND vol_20d high | +0.002 |
| volume | volume_vs_20d high | +0.001 |
| market | market_vol_20d high | +0.001 |
| calendar | weekday high | +0.000 |
| attention | tweets_1d high AND tweets_5d NOT high | +0.000 |
| sentiment | share_positive high AND share_negative high | -0.000 |
| emb:tweets_finbert | emb:tweets_finbert:like_prototype_3 high AND emb:tweets_finbert:like_prototype_4 NOT high | +0.000 |
| emb:tweets_bge | emb:tweets_bge:like_prototype_2 NOT high AND emb:tweets_bge:like_prototype_3 NOT high | +0.000 |

**stocknet_up**

| group | formula | coefficient |
|---|---|---|
| momentum | ret_1d NOT high AND ret_20d NOT high | +0.057 |
| volatility | abs_ret_1d NOT high | +0.090 |
| volume | volume_vs_20d high | +0.035 |
| market | market_vol_20d high | +0.089 |
| calendar | weekday high | +0.023 |
| attention | tweets_1d high AND tweets_5d high | +0.044 |
| sentiment | share_negative high | +0.009 |
| emb:tweets_finbert | emb:tweets_finbert:like_prototype_4 NOT high | +0.016 |
| emb:tweets_bge | emb:tweets_bge:like_prototype_2 high | +0.027 |
