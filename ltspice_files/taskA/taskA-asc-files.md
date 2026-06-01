# 課題A `.asc` ファイル

このファイルは古いメモである。現在は、4種類の解析をそれぞれ説明しやすい回路で行うため、次の新しいファイルを使う。

## ファイル一覧

```text
taskA-01-dc-voltage-divider.asc
taskA-02-ac-rc-lowpass.asc
taskA-03-tran-rc-step.asc
taskA-04-temp-tempco-divider.asc
```

詳しい説明は `taskA-four-analysis-asc.md` を参照する。

## 1. taskA-01-dc-voltage-divider.asc

目的:

- 分圧回路のDC解析。

設定:

```text
R1 = 1k
R2 = 1k
.dc V1 0 5 0.01
```

保存するもの:

- 回路図画像。
- `V(out)` のDC解析グラフ。

## 2. taskA-02-ac-rc-lowpass.asc

目的:

- RCローパスフィルタのAC解析。

設定:

```text
R1 = 10k
C1 = 0.01u
V1 = AC 1
.ac dec 100 10 1Meg
```

保存するもの:

- 回路図画像。
- `V(out)` の利得・位相グラフ。

## 3. taskA-03-tran-rc-step.asc

目的:

- RCローパスフィルタのステップ応答。

設定:

```text
R1 = 10k
C1 = 0.01u
V1 = PULSE(0 1 0 1u 1u 50m 100m)
.tran 0 0.05 0 10u
```

保存するもの:

- 回路図画像。
- 入力波形 `V(in)` と出力波形 `V(out)`。

## 4. taskA-04-temp-tempco-divider.asc

目的:

- 温度依存抵抗を含む分圧回路の温度解析。

設定:

```text
R1 = 1k
R2 = {Rnom*(1+alpha*(temp-25))}
.param Rnom=1k alpha=0.004
.dc V1 0 5 0.01
.temp -40 25 80
```

保存するもの:

- 回路図画像。
- 温度ごとの `V(out)`。

## 注意

`.asc` は手入力の省力化用である。LTspiceで開いた後、接続、素子値、解析コマンドを画面上で確認してから実行する。
