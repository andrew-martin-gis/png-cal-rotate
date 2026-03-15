# png-cal-rotate

Rotates the transformation matrix in JOSM `.png.cal` calibration files by a given number of degrees, without needing to re-calibrate from scratch.

## Usage

```
python png_cal_rotate.py
```

Place the script in the same directory as your `.png.cal` files and run it. An interactive menu lets you choose between:

- **Single** — rotate one file by exact name
- **Multiple** — rotate a set of files matching a shared prefix, suffix, or both
- **All** — rotate every `.png.cal` file in the directory

For each operation you'll be prompted for the direction (clockwise/counter-clockwise) and degrees of rotation.

## Requirements

- Python 3 — uses only standard library modules (`os`, `math`).
- `.png.cal` files must be created in JOSM before running this script.
