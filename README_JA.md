# ZeroZenZero

## 🌱 Project Philosophy
科学的検証と詩的物語を同時に再現可能にするAIパイプライン。

## 1画素のNDVIを再現する

Python 3.10以上でリポジトリの直下から実行します。

```sh
python analyze_ndvi.py 0.2 0.6
python -m pip install -r requirements.txt
python -m pytest
```

入力は赤、近赤外の順で、0〜1に正規化した反射率です。例の結果は
`0.50000000`。両方が0なら分母が0のため `nodata` と表示します。
認証や衛星画像の取得は不要です。以前の説明にあったGeoTIFF処理・
精度評価・レポート生成スクリプトはこの版には含まれていません。
