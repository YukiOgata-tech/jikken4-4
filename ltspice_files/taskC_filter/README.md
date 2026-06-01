# 課題C OPアンプフィルタ回路 入力手順

課題Cでは、OPアンプで構成したフィルタ回路にノイズ付き正弦波信号を入力し、ノイズ除去特性を調べる。

ここでは、反転形アクティブローパスフィルタを使う方針にする。

参考Netlist:

```text
active_lowpass_ac_reference.cir
active_lowpass_transient_pwl_reference.cir
```

## 1. 回路構成

```text
Vin -- R1 --+---- OP amp (-)
            |
            +-- Rf --+
            |        |
            +-- C ---+---- Vout

OP amp (+) -- GND
```

素子値候補:

```text
R1 = 10k
Rf = 10k
C = 0.01u
```

カットオフ周波数:

```text
fc = 1 / (2πRfC)
   ≈ 1.59 kHz
```

低周波利得:

```text
|Av| = Rf/R1 = 1
```

反転回路なので、低周波では位相が反転する。

## 2. GUIで入力する手順

1. OPアンプを置く。
2. OPアンプの非反転入力 `+` をグランドへ接続する。
3. 入力電圧源 `Vin` を置く。
4. `Vin` から抵抗 `R1` を通してOPアンプの反転入力 `-` へ接続する。
5. OPアンプ出力 `Vout` から反転入力 `-` へ、抵抗 `Rf` を接続する。
6. OPアンプ出力 `Vout` から反転入力 `-` へ、コンデンサ `C` も並列に接続する。
7. OPアンプの電源端子に `+10 V`, `-10 V` を接続する。
8. グランドを忘れずに置く。

## 3. AC解析

目的:

フィルタの周波数特性を調べる。

操作:

1. 入力電圧源を右クリックする。
2. `Advanced` を開く。
3. `AC Amplitude` に `1` を入れる。
4. 解析設定で `AC analysis` を選ぶ。
5. 次のように設定する。

```text
Type of sweep: Decade
Number of points per decade: 100
Start frequency: 10
Stop frequency: 1Meg
```

6. Runする。
7. 出力ノードをクリックする。
8. 利得と位相を確認する。

見るべき点:

- 低周波で利得がほぼ0 dB。
- `fc ≈ 1.59 kHz` 付近で約-3 dB。
- 高周波で利得が低下する。

## 4. 素子値変更

変更候補:

```text
C = 0.0047u, 0.01u, 0.022u
```

または

```text
Rf = 4.7k, 10k, 22k
```

理論的には、

```text
fc = 1 / (2πRfC)
```

なので、`Rf` または `C` を大きくするとカットオフ周波数は低くなる。

## 5. ノイズ付きCSV信号

Pythonスクリプト:

```text
scripts/generate_taskC_noisy_signal.py
```

生成CSV:

```text
outputs/data/taskC_noisy_input.csv
```

信号条件:

```text
サンプリング周波数: 100 kHz
時間範囲: 0 s から 0.1 s
基本信号: 100 Hz, 振幅1.0 V
ノイズ: 10 kHz, 振幅0.3 V
```

入力信号:

```text
vin(t) = sin(2π 100 t) + 0.3 sin(2π 10000 t)
```

## 6. CSVを電圧源に読み込む

1. 電圧源を置く。
2. 電圧源を右クリックする。
3. `Advanced` を開く。
4. `PWL FILE` を選ぶ。
5. `Browse` を押す。
6. `outputs/data/taskC_noisy_input.csv` を選ぶ。
7. CSVが見えない場合は、ファイルタイプを `All Files (*.*)` にする。
8. `OK` を押す。

## 7. 過渡解析

CSVの時間範囲が0.1 sなので、過渡解析も0.1 sにする。

設定:

```text
Transient
Stop time: 0.1
Maximum timestep: 1u
```

Run後に表示する波形:

- 入力 `Vin`
- 出力 `Vout`

見るべき点:

- 入力波形は高周波ノイズで細かく揺れる。
- 出力波形では高周波成分が小さくなる。
- 正弦波の主要成分は残る。

## 8. データ出力

Pythonで比較するため、LTspiceから入力と出力をテキスト出力する。

操作:

1. 波形ウィンドウを表示する。
2. `File -> Export data as text` を選ぶ。
3. `V(in)` と `V(out)` を選ぶ。
4. `outputs/data/` などに保存する。

その後、Pythonで以下を比較する。

- 入力波形と出力波形
- FFT
- 100 Hz成分と10 kHz成分の大きさ
