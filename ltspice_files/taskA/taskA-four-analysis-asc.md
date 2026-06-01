# 課題A 4解析用 `.asc` ファイル

課題Aの4種類の解析を、それぞれ説明しやすい回路で行うためのLTspice回路図ファイルである。

## 使うファイル

```text
taskA-01-dc-voltage-divider.asc
taskA-02-ac-rc-lowpass.asc
taskA-03-tran-rc-step.asc
taskA-04-temp-tempco-divider.asc
```

古い `taskA-01-rc-lowpass-ac.asc` などは配線確認用として残っていても使わない。上の4本を使う。

## 1. DC解析

ファイル:

```text
taskA-01-dc-voltage-divider.asc
```

回路:

```text
Vin -- R1 -- out -- R2 -- GND
```

値:

```text
R1 = 1k
R2 = 1k
.dc V1 0 5 0.01
```

見るもの:

- `V(out)`

理論:

```text
Vout = Vin * R2/(R1+R2) = 0.5 Vin
```

## 2. AC解析

ファイル:

```text
taskA-02-ac-rc-lowpass.asc
```

回路:

```text
Vin -- R1 -- out
              |
              C1
              |
             GND
```

値:

```text
R1 = 10k
C1 = 0.01u
V1 = AC 1
.ac dec 100 10 1Meg
```

見るもの:

- `V(out)` の利得
- `V(out)` の位相

理論:

```text
fc = 1/(2*pi*R1*C1) = 1.59 kHz
```

## 3. 過渡解析

ファイル:

```text
taskA-03-tran-rc-step.asc
```

回路:

```text
Vin -- R1 -- out
              |
              C1
              |
             GND
```

値:

```text
R1 = 10k
C1 = 0.01u
V1 = PULSE(0 1 0 1u 1u 50m 100m)
.tran 0 0.05 0 10u
```

見るもの:

- `V(in)`
- `V(out)`

理論:

```text
tau = R1*C1 = 100 us
Vout(t) = 1 - exp(-t/tau)
```

## 4. 温度解析

ファイル:

```text
taskA-04-temp-tempco-divider.asc
```

回路:

```text
Vin -- R1 -- out -- R2 -- GND
```

値:

```text
R1 = 1k
R2 = {Rnom*(1+alpha*(temp-25))}
Rnom = 1k
alpha = 0.004
.dc V1 0 5 0.01
.temp -40 25 80
```

見るもの:

- `V(out)`

理論:

温度により `R2` が変化するため、分圧比

```text
Vout = Vin * R2/(R1+R2)
```

が温度ごとに変化する。

## 開いたときの確認

各ファイルをLTspiceで開いたら、まず部品が次のようにつながっているか見る。

DC/温度解析:

```text
V1上端 -> R1 -> out -> R2 -> GND
V1下端 -> GND
```

AC/過渡解析:

```text
V1上端 -> R1 -> out
out -> C1 -> GND
V1下端 -> GND
```

配線がずれていたら、そのスクショを送ること。
