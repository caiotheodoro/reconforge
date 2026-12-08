# Brand

The README art. A ledger entry and a bank entry are two notched blocks. They match when the tab fits the socket.

## Palette

| Role | On light `#ffffff` | On dark `#0d1117` |
|---|---|---|
| Loud: labels, figure marks and text, the mark's ledger block | `#111111` | `#fffff5` |
| Mass: bank blocks in the hero | `#ecebe0` | `#212830` |
| Mass, second step: ledger blocks in the hero, figure tracks | `#d9d8cb` | `#2f3742` |
| Muted: figure note, badges | `#666660` | `#9a9a90` |
| Cobalt: the mark's statement block, the hero's unmatched pair | `#0047ab` (8.44:1) | mark `#4d7dff` (5.13:1), hero `#4470e6` (4.24:1) |

Flat fills only, no strokes, square corners. The ground is transparent. The hero's cobalt covers more area than the mark's, so on dark it is a step lower to stop it glowing. The figure and the badges carry no cobalt.

## Mark

`docs/assets/mark-light.svg`, `mark-dark.svg`. Canvas `0 0 60 60`, no letters.

- Ledger block, ink: a bar `60 x 28` at the top with a tab `18 x 12` hanging from x = 12.
- Statement block, cobalt: a bar `60 x 28` at the bottom with a socket `26 x 12` cut at x = 8.
- The two never touch. The gap is 4 on every side of the tab.

In one colour, fill both paths with ink.

## Hero

`docs/assets/hero-light.svg`, `hero-dark.svg`. Canvas `0 0 880 240`, the mark's proportions at 1.75: bar 49, tab 21, gap 7. Both files share every path; only the fills differ.

Six ledger blocks sit in a row from x = 160 to 840, 20 apart, each above its bank block. Widths run from 80 to 120 and each tab has its own place and width, so a block fits one partner only. Five pairs key together in the two mass tones. In the fifth pair the socket is 36 to the right of the tab, so the bank block sits a tab lower; both of its blocks are cobalt, and nothing else is. Two labels, `ledger` and `bank`, are Satoshi Medium 28 outlined to paths, on a left edge at x = 40, each centred on its row. It is an illustration of the task, not a plot of a result.

Mark and hero have no build step. Edit the paths to change them.

## Figure

`scripts/make_readme_figure.py` reads `paper/generated/tab_seeds.tex` and `paper/generated/numbers.tex` and writes `docs/assets/fig-seed-spread-light.svg` and `fig-seed-spread-dark.svg`. It types no number and rounds nothing. Dots, bars, labels and numbers are loud, tracks are the second mass step, the note is muted; the dark file draws dots and bars a step thinner. Run it after `make paper` changes those files:

    python3 scripts/make_readme_figure.py            # write both themes
    python3 scripts/make_readme_figure.py --check    # fail if they are stale
