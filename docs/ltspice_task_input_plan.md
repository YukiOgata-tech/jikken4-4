# 実験Ⅳ-4 LTspice入力作業セット

この文書は、課題A、課題B、課題Cについて、LTspiceで入力する回路、素子値、解析条件、保存すべき結果をまとめた作業セットである。

実際の提出用結果は、LTspiceで回路を開く、またはGUIで入力し直し、接続と値を確認してから実行したものを使う。

## 1. 作成した作業ファイル

```text
ltspice_files/
├── taskA/
│   ├── README.md
│   ├── taskA-asc-files.md
│   ├── taskA-01-rc-lowpass-ac.asc
│   ├── taskA-02-rc-lowpass-tran.asc
│   ├── taskA-03-diode-dc-temp.asc
│   ├── taskA_diode_dc_temp.cir
│   └── taskA_rc_lowpass_ac_tran.cir
├── taskB_wien_bridge/
│   ├── README.md
│   ├── taskB-asc-files.md
│   ├── taskB-01-wien-bridge-behavioral.asc
│   └── wien_bridge_reference_behavioral.cir
└── taskC_filter/
    ├── README.md
    ├── taskC-asc-files.md
    ├── taskC-01-active-lowpass-ac-behavioral.asc
    ├── taskC-02-active-lowpass-pwl-behavioral.asc
    ├── active_lowpass_ac_reference.cir
    └── active_lowpass_transient_pwl_reference.cir
```

`.asc` はLTspiceの回路図ファイルであり、手入力を減らす目的で作成した。まず `.asc` をLTspiceで開き、接続・素子値・解析コマンドを確認してから実行する。

課題C用のPythonファイル:

```text
scripts/generate_taskC_noisy_signal.py
```

生成されるCSV:

```text
outputs/data/taskC_noisy_input.csv
```

## 2. 課題Aの方針

課題Aは、解析ごとに説明しやすい回路を使う方針にする。

- AC解析・過渡解析: RCローパスフィルタ
- DC解析・温度解析: ダイオード + 抵抗回路

課題Aでは、DC解析、AC解析、過渡解析、温度解析を示す必要がある。また、1つの回路についてNetlistを出力し、結線情報を説明する必要がある。

Netlist説明には、RCローパスフィルタかダイオード回路のどちらか一方を使えばよい。説明しやすいのはRCローパスフィルタである。

## 3. 課題Bの方針

課題Bは、指定値のウィーンブリッジ発振回路を作る。

指定値:

```text
R1 = R2 = 30 kΩ
C1 = C2 = 5305 pF
Ra = 30 kΩ
Rb = 100 kΩ
VCC = +10 V
VEE = -10 V
```

参考Netlistでは、OPアンプ部分を理想的な電圧制限付き増幅器で表している。これは接続確認と解析条件の参考用である。実際の課題では、LTspiceのOPアンプ部品を選定し、両電源で動作させた回路図を作成する。

## 4. 課題Cの方針

課題Cは、反転形アクティブローパスフィルタを使う方針にする。

素子値候補:

```text
R1 = 10 kΩ
Rf = 10 kΩ
C = 0.01 μF
```

カットオフ周波数:

```text
fc = 1 / (2πRfC) ≈ 1.59 kHz
```

入力信号候補:

```text
100 Hzの正弦波 + 10 kHzの高周波ノイズ
```

この条件では、

```text
100 Hz < 1.59 kHz < 10 kHz
```

となるため、100 Hzの信号を通し、10 kHzの高周波ノイズを減衰させる説明がしやすい。

## 5. 保存すべきもの

課題A:

- 回路図画像
- DC解析結果
- AC解析結果、位相を含む
- 過渡解析結果
- 温度解析結果
- Netlist

課題B:

- ウィーンブリッジ回路図
- 使用OPアンプ型番
- 発振開始から定常状態までの波形
- 主な接点電圧・電流
- 歪対策前後の波形
- 歪対策後のFFT
- 素子値変更時の発振周波数
- 電力条件を満たさない場合の波形

課題C:

- フィルタ回路図
- AC解析による周波数特性
- 素子値変更時の周波数特性
- Pythonで生成したCSV信号
- 入力波形と出力波形
- 入出力のFFTまたは周波数成分比較
