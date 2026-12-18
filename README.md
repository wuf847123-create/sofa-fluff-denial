# I Never Laid a Paw on It

Entry for the make.fun bounty
[Sofa Fluff Denial: Pairwise Image Judge](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1).

A golden retriever sits proudly amid exploded sofa-cushion fluff, solemnly
swearing it never touched the cushion — one paw raised in an oath of
innocence, the other paw planted squarely on the torn cushion, and a wisp
of stuffing caught in the corner of its tightly closed mouth.

## Run

```sh
python3 main.py
```

This copies the bundled `entry.png` (1024×1024, under 1 MiB) to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`), byte for
byte, so repeated runs produce identical output. No network access.

## Files

- `main.py` — the entry program
- `entry.png` — the 1024×1024 picture
- `LICENSE` — MIT
