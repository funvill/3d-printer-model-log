# Petal Wall

2026-12-19

![The first wall lit from underneath in green, blue, pink and red](finished.webp)

A wall of 19 agave-leaf petals on hex bases, with an LED hidden under each petal. Every part comes out of an editor that runs in the browser.

**Write-up, photos and what I'd change: [Petal Wall](https://blog.abluestar.com/petal-wall-first-print/)**

**Editor: [blog.abluestar.com/petal-wall](https://blog.abluestar.com/petal-wall/)**. This is [the design I printed](https://blog.abluestar.com/petal-wall/#v=1.0.8&rings=2&tipCurl=0.3&extraReach=0&numbers=false&seed=0).

## Files

- `petal-wall-v1.0.8-petals-plate-1.stl` to `-3.stl` - the 19 petals, laid out on three beds.
- `petal-wall-v1.0.8-bases-plate-1.stl` and `-2.stl` - the 19 bases, on two beds.
- `petal-wall-v1.0.8-cleat-panel-1.stl`, `-2.stl`, `-cleat-wall-1.stl` and `-2.stl` - the French cleat that hangs it, in two halves.
- `petal-wall-v1.0.8-orcaslicer.3mf` - an OrcaSlicer project with my settings and a few of the parts.
- `petal-wall-v1.0.8-assembly-order.txt` and `-assembly-map.svg` - how it goes together, and which petal goes where.
- `petal-wall-v1.0.8-preset.json` - the design's settings.
- [`print-feedback.md`](print-feedback.md) - everything I noted from this print, with research and options for each problem.
- [`editor/`](editor/) - the source code for the editor.

The bases are [the hexagon base](../core/hexagon-base/), and the lights run on [the LED firmware](../core/led-firmware/).

## Print record

- Printer: Prusa MK3.5
- Filament: PLA, white petals and black bases
- Filament used: 523 g for the petals and the bases (slicer estimate)
- Print time: 27 h 24 min for the petals and the bases (slicer estimate)
- Layer height, walls, infill: 0.2 mm layers, 3 walls and 15% infill
- Supports: none

[All prints](https://blog.abluestar.com/projects/2026-3d-print-log/)
