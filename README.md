# 3D printer model log

The model files for the 3D prints I've written up on [blog.abluestar.com](https://blog.abluestar.com/).

The list of every print, with links to the write-ups, is on the project page: **[3D print log](https://blog.abluestar.com/projects/2026-3d-print-log/)**. Running totals of filament and print time are on the [print log page](https://blog.abluestar.com/print-log/).

## How this repo is laid out

One folder per print, named `YYYY-MM-DD-model-name`. Each folder has:

- the model files that were printed (3MF, or STL),
- `finished.webp`, a photo of the finished print,
- `README.md`, with the print details and a link to the blog post.

Parts I use in more than one project are in [`core/`](core/), each with its own version number:

- [`core/hexagon-base`](core/hexagon-base/), a hex base that holds one LED
- [`core/led-firmware`](core/led-firmware/), ESP32 firmware for the LEDs

## Prints

Newest first.

| Date | Model | Files | Write-up |
|---|---|---|---|
| 2027-01-01 | Glowing morel mushrooms | [2027-01-01-glowing-morel-mushrooms](2027-01-01-glowing-morel-mushrooms/) | [Glowing morel mushrooms](https://blog.abluestar.com/glowing-morel-mushrooms/) |
| 2027-01-01 | Corner oyster mushroom shelf | [2027-01-01-corner-oyster-mushroom-shelf](2027-01-01-corner-oyster-mushroom-shelf/) | [Corner oyster mushroom shelf](https://blog.abluestar.com/corner-oyster-mushroom-shelf/) |
| 2026-12-31 | Small oyster mushroom shelf, second version | [2026-12-31-small-oyster-mushroom-shelf](2026-12-31-small-oyster-mushroom-shelf/) | [Small oyster mushroom shelf - the second version](https://blog.abluestar.com/small-oyster-mushroom-shelf/) |
| 2026-12-30 | Mushroom shelf, first print | [2026-12-30-mushroom-shelf](2026-12-30-mushroom-shelf/) | [Mushroom shelf - the first print](https://blog.abluestar.com/mushroom-shelf-first-print/) |
| 2026-12-24 | Under the sea wall | [2026-12-24-under-the-sea-wall](2026-12-24-under-the-sea-wall/) | [Under the sea wall](https://blog.abluestar.com/under-the-sea-wall/) |
| 2026-12-23 | Desktop organizer | [2026-12-23-desktop-organizer](2026-12-23-desktop-organizer/) | [Desktop organizer](https://blog.abluestar.com/desktop-organizer/) |
| 2026-12-20 | Tentacle wall | [2026-12-20-tentacle-wall](2026-12-20-tentacle-wall/) | [Tentacle wall](https://blog.abluestar.com/tentacle-wall/) |
| 2026-12-19 | Petal Wall | [2026-12-19-petal-wall](2026-12-19-petal-wall/) | [Petal Wall](https://blog.abluestar.com/petal-wall-first-print/) |

## License

Everything in this repo is released under [CC0 1.0 Universal](LICENSE), a public domain dedication. Use the models however you like. No attribution needed.

The petal wall editor includes a few libraries and a font made by other people. Those keep their own licenses, listed in [THIRD-PARTY.md](THIRD-PARTY.md).

u/funvill - abluestar.com
