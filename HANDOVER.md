# Handover — PhD thesis / image embeddings stream (ibalab)

Read this first in a new session. Owner: Aleksa. Status as of 20 Dec 2026.

## Repo and branches

- Clone: `~/code/ibalab` (public repo `aleksa-r/ibalab`); there is only one clone. Data, models, run outputs and
  code snapshots live in `local/` next to the code, which git ignores.
- `infra/expansion` (on origin): the dataset expansion and the image work (E30–E38), with `data/expansion` and the
  `method/*` branches merged in. Not yet merged into `main`; open a pull request once the E38 write-up is done.
- `study2-transfer`: merged into `main` (E23–E26 included); nothing left to push.
- Results: `local/results` (E36, E37, E38 with `E38_stage3` and `E38_fresh`); embedding models: `local/models`;
  prepared images: `local/prepared`. Raw data, Python environments and snapshots are in `local/` too; see
  `local/README.txt`.

## Rules

- Keep WealthWalut, metaheuristics and quant-finance trading out of this repo and its docs.
- Commit as aleksa-r. No co-author, sign-off or tool lines in commits or pull requests; no assistant configuration
  files in git; never commit `.env`.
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

## Thesis milestones (Q1 2027)

- January: chapter map (which papers and experiments go where); the E38 image-embedding results written up for the
  thesis (stages 1–4, chapter "Multimodal inputs and image embeddings" in the chapter map).
- February: tagged ibalab release with README and a reproducible example; thesis Overleaf project linked to a
  separate GitHub repo.
- March: methods chapter outline in Overleaf, synced to GitHub.

## Next steps

1. Write the E38 thesis section from stages 1–4.
2. Open the pull request `infra/expansion` → `main`.
3. Optional: BreastMNIST at 128 px; dropping statements per class.
4. `test_hf_confirmation`: not among the tests in `tests/`; all 123 pass and ruff is clean on this branch in a fresh
   install (20 Dec 2026). If it is a script under `local/`, check it on the Mac.
