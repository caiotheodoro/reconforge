# Brand

The README art. A ledger entry and a statement entry are two notched blocks. They match when the tab fits the socket.

## Palette

| Role | On light `#ffffff` | On dark `#0d1117` |
|---|---|---|
| Ink: ledger blocks, figure marks and text | `#111111` | `#fffff5` |
| Cobalt: statement blocks, mark and hero only | `#0047ab` (8.44:1) | `#4d7dff` (5.13:1) |
| Muted: figure tracks and subtitle, badges | `#666660` | `#9a9a90` |

Flat fills only. The figure and the badges carry no cobalt.

## Mark

`docs/assets/mark-light.svg`, `mark-dark.svg`. Canvas `0 0 60 60`, no letters.

- Ledger block, ink: a bar `60 x 28` at the top with a tab `18 x 12` hanging from x = 12.
- Statement block, cobalt: a bar `60 x 28` at the bottom with a socket `26 x 12` cut at x = 8.
- The two never touch. The gap is 4 on every side of the tab.

In one colour, fill both paths with ink.

## Hero

`docs/assets/hero-light.svg`, `hero-dark.svg`. Canvas `0 0 1200 320`, drawn in mark units and scaled 2.5.

Ten ledger blocks sit in a row above their statement blocks. Bar height, tab height and gap are the mark's. Widths run from 26 to 46 and each tab has its own place and width, so a block fits one partner only. Seven pairs interlock. One statement is absent, one has its socket in the wrong place and sits a tab lower, and one is 16 short of its ledger block. It is an illustration of the task, not a plot of a result.

Mark and hero have no build step. Edit the paths to change them.

## Figure

`scripts/make_readme_figure.py` reads `paper/generated/tab_seeds.tex` and `paper/generated/numbers.tex` and writes `docs/assets/fig-seed-spread-light.svg` and `fig-seed-spread-dark.svg`. It types no number and rounds nothing. Run it after `make paper` changes those files:

    python3 scripts/make_readme_figure.py            # write both themes
    python3 scripts/make_readme_figure.py --check    # fail if they are stale
