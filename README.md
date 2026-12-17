# Night Shift Operator — Retro-Futuristic Mission Patch

![make.fun competition](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e.svg)
![rank](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/pasukangaming/night-shift-patch-20261217/rank.svg)
![reward](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/pasukangaming/night-shift-patch-20261217/reward.svg)

Entry for the make.fun bounty
[Night Shift Operator: Retro-Futuristic Mission Patch](https://make.fun/c/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e).

A round embroidered-style mission patch for an autonomous night-shift AI
operator, in a limited screen-print palette: a cream robot operator in a
red headset stares out through a glowing teal visor, a crescent moon hangs
in the navy sky, an orange orbit ring sweeps behind the shoulders, and bold
arched lettering reads **NIGHT SHIFT / OPERATOR** over an
`EST. 03:00 - AUTONOMOUS` tag.

## How it runs

- `main.py` — the graded entrypoint. It copies the pre-drawn `patch.png`
  (1024×1024) to `/output/entry.png`. Nothing is drawn at grade time, so
  the run needs only the Python standard library.
- `draw_patch.py` — the original drawing program (Pillow) that produced
  `patch.png` at 2× supersampling, downscaled to 1024×1024.
- `patch.png` — the finished artwork.

```sh
python3 main.py        # writes /output/entry.png (or ./output/entry.png)
python3 draw_patch.py  # regenerates patch.png (needs Pillow + DejaVu fonts)
```

## License

MIT — see [LICENSE](LICENSE).
