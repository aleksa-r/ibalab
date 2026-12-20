# Handover — PhD thesis / image embeddings stream (ibalab)

Read this first in a new session. Owner: Aleksa. Status as of 20 Dec 2026.

## Repo and branches

- Clone: `~/code/ibalab` (public repo `aleksa-r/ibalab`). It is also mounted in Claude sessions as `ibalab`; there is
  only one clone.
- `infra/expansion`: the image work (E36–E38), 24 commits ahead of the Mac's last fetch of origin; the newest is
  c2fe3f8 (E38 stage 4). **Push it** (`git push origin infra/expansion`).
- `study2-transfer` (checked out): 4 commits ahead of origin (E23–E26, two marked WIP).
- Results on the Mac outside the repo: `~/code/ibalab/local/results/E36`, `E37`, `E38` (`E38_stage3`, `E38_fresh`).
- Embedding models: `~/code/ibalab/local/models`; prepared images: `~/code/ibalab/local/prepared`.
- Everything local to the repo (raw data, models, Python packages for Claude Science runs, results, snapshots) is in `local/`, which is excluded from git; see `local/README.txt`.

## Rules

- Keep WealthWalut, metaheuristics and quant-finance trading out of this repo and its docs.
- Commit as `git -c user.name=aleksa-r -c user.email=aleksaradosavcevic@gmail.com commit ...`; no Co-authored-by,
  sign-off or mention of Claude; no CLAUDE.md, skills or Claude files; never commit `.env`.
- Freeze plans and claims before running on new data; compare results only within one machine; `--jobs 2`.
- Work autonomously; take the recommended option and say what was chosen.

## Where E38 stands (docs/results/E38_*.md)

- Stage 2: named concepts from BiomedCLIP and SigLIP (`E38_STAGE2_CONCEPTS.md`).
- Stage 3 (`E38_STAGE3_READABILITY.md`): concepts carry 58 % (Blood) / 63 % (Breast) of the evidence; one literal
  per statement cuts the Blood model 183 → 125 literals (log loss 0.072 → 0.074); class-prototype pictures coherent;
  BreastMNIST has 10 of 156 test images as near-duplicates of training images.
- Stage 4, three tasks not used before, claims frozen first (`E38_FRESH_PLAN.md`, `E38_STAGE4_FRESH.md`):
  P1 holds, P2 holds, S1 fails, S2 holds 3/3, S3 holds 3/3. The concept form is best on chest X-ray (0.214),
  within 2 % of the linear model on breast ultrasound, 29 % behind it on brain MRI.

## Next steps

1. Push `infra/expansion`; decide whether `study2-transfer`'s WIP commits are ready to push.
2. Optional: BreastMNIST at 128 px; dropping statements per class.
3. Write the E38 chapter section for the thesis from stages 2–4.
4. Old: investigate the `test_hf_confirmation` failure.
