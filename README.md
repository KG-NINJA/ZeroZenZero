# ZeroZenZero
> An AI-powered pipeline for reproducible science and poetic storytelling.
> "ZeroZenZero aims to make scientific analysis as reproducible as poetry—anyone, anywhere, anytime."

## 🌱 Project Philosophy
ZeroZenZero aims to blend scientific reproducibility with intuitive, poetic narrative.  
Every output can be regenerated and verified by both humans and AI agents.

## Reproduce the single-pixel reference

From the repository root with Python 3.10+:

```sh
python analyze_ndvi.py 0.2 0.6
python -m pip install -r requirements.txt
python -m pytest
```

The example prints `0.50000000`. Arguments are normalized **red, then
near-infrared** reflectance in [0, 1], not raw sensor counts. NDVI is
(NIR − red) / (NIR + red). Two zero inputs produce `nodata`, not a zero
index. No credentials, downloads of imagery or external services are needed.

This checkout provides the numerical reference and tests. The previously
described GeoTIFF, evaluation and writeup scripts are not included.

[日本語](README_JA.md)
