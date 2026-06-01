# 課題A PDFデフォルト例 `.asc`

実験解説PDF p.12-15で説明に使われている回路例に合わせたLTspice回路図ファイルである。課題Aでは「本資料シート12〜15と同様な回路でもよい」と書かれているため、こちらを優先して使う。

## 使うファイル

```text
taskA-01-default-dc-transistor.asc
taskA-02-default-ac-condenser.asc
taskA-03-default-tran-condenser.asc
taskA-04-default-temp-transistor.asc
```

## 1. DC解析: トランジスタ静特性

ファイル:

```text
taskA-01-default-dc-transistor.asc
```

PDF対応:

- 実験解説PDF p.12 図3

回路:

- NPNトランジスタ `Q1 = 2N2222`
- コレクタ側に電圧源 `V1`
- ベース側に電流源 `I1`
- エミッタはグランド

解析:

```text
.dc V1 0 10 0.5 I1 50u 500u 50u
```

見るもの:

- `Ic(Q1)` またはトランジスタをクリックしてコレクタ電流。

## 2. AC解析: コンデンサ回路

ファイル:

```text
taskA-02-default-ac-condenser.asc
```

PDF対応:

- 実験解説PDF p.13 図4

回路:

- 電圧源 `V1 = AC 5`
- 直列コンデンサ `C1 = 10u`
- 抵抗 `R1 = 1k`
- 出力は `C1` と `R1` の間の `out`

解析:

```text
.ac lin 200 10 500
```

見るもの:

- `V(out)` の振幅と位相。

## 3. 過渡解析: コンデンサ回路

ファイル:

```text
taskA-03-default-tran-condenser.asc
```

PDF対応:

- 実験解説PDF p.14 図5

回路:

- AC解析と同じ直列C-R回路
- 入力はパルス波

解析:

```text
V1 = PULSE(0 5 0 0.01m 0.01m 100m 200m)
.tran 200m
```

見るもの:

- `V(in)`
- `V(out)`

## 4. 温度解析: トランジスタ静特性

ファイル:

```text
taskA-04-default-temp-transistor.asc
```

PDF対応:

- 実験解説PDF p.15 図6

回路:

- DC解析と同じトランジスタ回路

解析:

```text
.dc V1 0 10 0.5
.temp -40 25 80
```

見るもの:

- `Ic(Q1)`。

## 注意

PDFの図に合わせることを優先している。回路を開いたら、接続、素子値、解析コマンドを確認してからRunする。
