# 課題C `.asc` ファイル

## ファイル一覧

```text
taskC-01-active-lowpass-ac-behavioral.asc
taskC-02-active-lowpass-pwl-behavioral.asc
```

どちらも反転形アクティブローパスフィルタの参考回路である。OPアンプは制限付きビヘイビア電圧源で近似している。

## 1. taskC-01-active-lowpass-ac-behavioral.asc

目的:

- 周波数特性をAC解析で確認する。

設定:

```text
Rin = 10k
Rf = 10k
Cf = 0.01u
Vin = AC 1
.ac dec 100 10 1Meg
```

開いたら確認すること:

1. 入力 `in` から `Rin` を通って反転入力 `vminus` に接続されている。
2. `Rf` と `Cf` が出力 `out` から `vminus` へ並列に接続されている。
3. 非反転入力 `vplus` が `Rbias=1Meg` を通してグランドへ接続されている。
4. `.ac dec 100 10 1Meg` が置かれている。

実行後に見るもの:

- `V(out)`
- 必要に応じて `V(out)/V(in)`

## 2. taskC-02-active-lowpass-pwl-behavioral.asc

目的:

- Pythonで作成したCSV入力をPWL FILEとして読み込み、過渡解析でノイズ除去を見る。

設定:

```text
Vin = PWL FILE="../../outputs/data/taskC_noisy_input.csv"
.tran 0 0.1 0 1u
```

開いたら確認すること:

1. `outputs/data/taskC_noisy_input.csv` が存在する。
2. 電圧源 `Vin` がPWL FILEを参照している。
3. ファイルが見つからない場合は、電圧源を右クリックして `Advanced -> PWL FILE -> Browse` からCSVを選び直す。

実行後に見るもの:

- 入力 `V(in)`
- 出力 `V(out)`

## 注意

この回路は参考用である。課題Cの最終レポートでは、選定したOPアンプ部品を使った回路図を示す方が望ましい。ただし、接続、素子値、解析条件の確認にはこのファイルを利用できる。
