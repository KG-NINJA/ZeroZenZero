"""Single-pixel NDVI reference for normalized reflectances (no data download)."""

import argparse


def ndvi(red: float, nir: float) -> float | None:
    """Return None for a zero denominator, distinct from a valid NDVI of zero."""
    if not (0 <= red <= 1 and 0 <= nir <= 1):
        raise ValueError("red and nir must be finite normalized reflectances in [0, 1]")
    total = nir + red
    return (nir - red) / total if total else None


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("red", type=float)
    parser.add_argument("nir", type=float)
    args = parser.parse_args()
    try:
        value = ndvi(args.red, args.nir)
    except ValueError as exc:
        parser.error(str(exc))
    print("nodata" if value is None else f"{value:.8f}")


if __name__ == "__main__":
    main()
