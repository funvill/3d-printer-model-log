# Core

Parts I use in more than one project. They get fixed and improved here over time, and each has its own version number.

| Part | Version | What it is |
|---|---|---|
| [hexagon-base](hexagon-base/) | 1.0.0 | A 50 mm hex base that holds one LED and joins to more of the same |
| [led-firmware](led-firmware/) | 0.7.0 | ESP32-C3 firmware for the LEDs, with patterns and Home Assistant |

## Use a fixed version

The files on `main` can change. To point at a version that never does, use its git tag, named `<part>-v<version>`. The hexagon base is the only part with a tag so far:

https://github.com/funvill/3d-printer-model-log/tree/hexagon-base-v1.0.0/core/hexagon-base

## Change a part

1. Raise its version. The last number is for a fix that changes no dimension, the middle one for an addition that still fits older parts, and the first for a change that doesn't fit older parts.
2. Say what changed in the part's `CHANGELOG.md`, if it has one.
3. Commit, then tag the commit `<part>-v<version>`.
