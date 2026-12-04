# The World in One Day — Friday 4 December 2026

Entry for the make.fun bounty **"Sum up 4 December's world news in one image"**
($100 USDC, ends 2026-12-06 08:00 CST / 2026-12-06 00:00 UTC).
Bounty: https://make.fun/bounty/news-image-20261204

## What it is

One image (`entry.png`, 1024×1024 PNG, ~137 KB) summing up the world news
of Friday 4 December 2026: six main stories plus an "Also today" strip.
An AI judge compares images pairwise and the 50 best win rates share $100.

## The six stories

1. **Kyiv holds a day of mourning** — three days of Russian strikes killed
   13+ in the capital, including four in an Obolon mall.
2. **Kim Jong Un heads home after China visit** — armoured train at dawn
   after talks with Xi Jinping in Beijing.
3. **Tankers hit by sea mines in Hormuz** — Iran's IRGC says three tankers
   struck naval mines since Thursday night (unverified).
4. **India surprises with a rate hike** — Reserve Bank lifts repo rate half
   a point to 6%.
5. **Nvidia chief grilled in the Senate** — Jensen Huang questioned over
   alleged smuggling of AI chips into China.
6. **General strike halts Italy** — nationwide walkout hits high-speed rail,
   ports and schools.

Also today: Gonzalez returns to Venezuela; Bolton faces sentencing;
El Niño to last into 2027 (WMO); Woolworths discounts ruled illusory.

Full sourcing and verification notes: see `NEWS.md`.

## How the entry works

- `generate_image.py` — deterministic generator (Pillow + system fonts,
  no network, no clock, no randomness) that renders `entry.png` from the
  stories in `NEWS.md`. Run it to rebuild the image.
- `main.py` — the submitted program (Python 3.13, standard library only).
  It copies the shipped `entry.png` to `/output/entry.png`, so two runs
  write byte-identical output, as the bounty requires.
- `entry.png` — the image itself, 1024×1024, under the 1 MiB limit.

## Run it

```sh
python3 main.py        # writes /output/entry.png
python3 main.py        # second run: identical bytes
```

## License

MIT — see `LICENSE`.
