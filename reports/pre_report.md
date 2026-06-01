# 予習レポート

## 1の回答

図8のウィーンブリッジ発振回路は、OPアンプによる非反転増幅器と、RC回路による正帰還回路から構成される。発振が持続するためには、帰還を1周したときの位相が0度となり、かつループ利得の大きさが1以上になる必要がある。ここでは、RC帰還回路の帰還率を求め、周波数条件と電力条件を導出する。

図1に、図8のウィーンブリッジ発振回路を示す。

![図1 ウィーンブリッジ発振回路](../docs/extracted_pages/experiment_explanation/p023.png)

図1 挿入箇所: 実験解説PDFの図8、または自分でLTspice入力したウィーンブリッジ発振回路図。

OPアンプ出力電圧を `vout`、RC帰還回路を通って非反転入力端子へ戻る電圧を `v2` とする。帰還率を

```math
\beta = \frac{v_2}{v_{out}}
```

とおく。また、OPアンプの非反転増幅器の電圧利得を `A` とすると、ループ利得は

```math
A\beta
```

である。発振条件は、位相条件と電力条件として

```math
\operatorname{Im}(A\beta)=0
```

```math
\operatorname{Re}(A\beta)\geq 1
```

と表される。

まず、RC帰還回路のインピーダンスを求める。出力側から見て、直列側のインピーダンスを `Z1`、接地側の並列インピーダンスを `Z2` とする。直列側は抵抗 `R1` とコンデンサ `C1` の直列接続であるから、

```math
Z_1 = R_1+\frac{1}{j\omega C_1}
```

である。接地側は抵抗 `R2` とコンデンサ `C2` の並列接続であるから、

```math
Z_2
=
R_2 \parallel \frac{1}{j\omega C_2}
```

```math
Z_2
=
\frac{R_2\cdot \frac{1}{j\omega C_2}}
{R_2+\frac{1}{j\omega C_2}}
```

である。分母分子に `jωC2` を掛けると、

```math
Z_2
=
\frac{R_2}
{1+j\omega C_2R_2}
```

となる。

RC帰還回路は `Z1` と `Z2` による電圧分割回路であるから、

```math
\beta
=
\frac{v_2}{v_{out}}
=
\frac{Z_2}{Z_1+Z_2}
```

である。ここに `Z1`, `Z2` を代入すると、

```math
\beta
=
\frac{\frac{R_2}{1+j\omega C_2R_2}}
{R_1+\frac{1}{j\omega C_1}
+\frac{R_2}{1+j\omega C_2R_2}}
```

となる。分母分子に `jωC1(1+jωC2R2)` を掛けて整理する。

分子は、

```math
\frac{R_2}{1+j\omega C_2R_2}
\cdot j\omega C_1(1+j\omega C_2R_2)
=
j\omega C_1R_2
```

である。分母は、

```math
\left(
R_1+\frac{1}{j\omega C_1}
\right)
j\omega C_1(1+j\omega C_2R_2)
+
\frac{R_2}{1+j\omega C_2R_2}
j\omega C_1(1+j\omega C_2R_2)
```

である。第1項は、

```math
\left(
R_1+\frac{1}{j\omega C_1}
\right)
j\omega C_1(1+j\omega C_2R_2)
=
(1+j\omega C_1R_1)(1+j\omega C_2R_2)
```

となる。第2項は、

```math
j\omega C_1R_2
```

である。したがって、分母全体は、

```math
(1+j\omega C_1R_1)(1+j\omega C_2R_2)
+j\omega C_1R_2
```

である。これを展開すると、

```math
1
+j\omega C_2R_2
+j\omega C_1R_1
+(j\omega C_1R_1)(j\omega C_2R_2)
+j\omega C_1R_2
```

となる。ここで、

```math
(j\omega C_1R_1)(j\omega C_2R_2)
=
j^2\omega^2 C_1C_2R_1R_2
=
-\omega^2 C_1C_2R_1R_2
```

であるから、分母は、

```math
1-\omega^2 C_1C_2R_1R_2
+j\omega(C_1R_1+C_1R_2+C_2R_2)
```

となる。よって、帰還率は、

```math
\beta
=
\frac{j\omega C_1R_2}
{1-\omega^2 C_1C_2R_1R_2
+j\omega(C_1R_1+C_1R_2+C_2R_2)}
```

である。

ここで、分母の実部と虚部を、

```math
a = 1-\omega^2 C_1C_2R_1R_2
```

```math
b = \omega(C_1R_1+C_1R_2+C_2R_2)
```

とおくと、

```math
A\beta
=
A\frac{j\omega C_1R_2}{a+jb}
```

である。分母を実数化するために、分母分子に共役複素数 `a-jb` を掛ける。

```math
A\beta
=
A\frac{j\omega C_1R_2(a-jb)}
{(a+jb)(a-jb)}
```

分母は、

```math
(a+jb)(a-jb)=a^2+b^2
```

である。分子は、

```math
j\omega C_1R_2(a-jb)
=
ja\omega C_1R_2-j^2b\omega C_1R_2
```

```math
=
b\omega C_1R_2+ja\omega C_1R_2
```

である。したがって、

```math
A\beta
=
A
\frac{
b\omega C_1R_2+ja\omega C_1R_2
}
{a^2+b^2}
```

となる。この虚部が0になるためには、

```math
a\omega C_1R_2=0
```

であればよい。発振時には `ω≠0`, `C1≠0`, `R2≠0` であるから、

```math
a=0
```

である。したがって、

```math
1-\omega^2 C_1C_2R_1R_2=0
```

```math
\omega^2 C_1C_2R_1R_2=1
```

```math
\omega^2
=
\frac{1}{C_1C_2R_1R_2}
```

```math
\omega
=
\frac{1}{\sqrt{C_1C_2R_1R_2}}
```

となる。これが周波数条件である。したがって、発振周波数 `f` は、

```math
f
=
\frac{\omega}{2\pi}
=
\frac{1}{2\pi\sqrt{C_1C_2R_1R_2}}
```

である。特に `R1=R2=R`, `C1=C2=C` の場合は、

```math
\omega
=
\frac{1}{\sqrt{C^2R^2}}
=
\frac{1}{RC}
```

```math
f
=
\frac{1}{2\pi RC}
```

となる。

次に電力条件を求める。周波数条件を満たすとき、

```math
1-\omega^2 C_1C_2R_1R_2=0
```

であるから、帰還率は、

```math
\beta
=
\frac{j\omega C_1R_2}
{j\omega(C_1R_1+C_1R_2+C_2R_2)}
```

となる。分母分子の `jω` を約分すると、

```math
\beta
=
\frac{C_1R_2}
{C_1R_1+C_1R_2+C_2R_2}
```

である。分母分子を `C1R2` で割ると、

```math
\beta
=
\frac{1}
{
\frac{C_1R_1}{C_1R_2}
+\frac{C_1R_2}{C_1R_2}
+\frac{C_2R_2}{C_1R_2}
}
```

```math
\beta
=
\frac{1}
{
\frac{R_1}{R_2}
+1
+\frac{C_2}{C_1}
}
```

となる。

発振が開始または持続するためには、

```math
A\beta \geq 1
```

である必要がある。よって、

```math
A
\frac{1}
{
1+\frac{R_1}{R_2}+\frac{C_2}{C_1}
}
\geq 1
```

である。両辺に正の量

```math
1+\frac{R_1}{R_2}+\frac{C_2}{C_1}
```

を掛けると、

```math
A
\geq
1+\frac{R_1}{R_2}+\frac{C_2}{C_1}
```

となる。これが電力条件である。

非反転増幅器の利得は、負帰還抵抗を `Rb`、接地側抵抗を `Ra` とすると、

```math
A
=
1+\frac{R_b}{R_a}
```

である。したがって、ウィーンブリッジ発振回路の電力条件は、

```math
1+\frac{R_b}{R_a}
\geq
1+\frac{R_1}{R_2}+\frac{C_2}{C_1}
```

と書ける。

特に `R1=R2`, `C1=C2` の場合、

```math
1+\frac{R_1}{R_2}+\frac{C_2}{C_1}
=
1+1+1
=
3
```

であるから、

```math
A\geq 3
```

となる。すなわち、非反転増幅器の利得は3以上である必要がある。等号の場合は発振を持続する条件であり、実際には発振を開始させるためにわずかに3より大きい利得を設定することが多い。ただし利得が大きすぎると、出力振幅が大きくなり、OPアンプの出力飽和によって波形が歪む。

## 2の回答

OPアンプで構成したフィルタ回路として、反転形アクティブローパスフィルタを取り上げる。この回路は、入力抵抗 `R1`、帰還抵抗 `Rf`、帰還コンデンサ `C`、OPアンプから構成される。OPアンプの非反転入力端子を接地し、入力信号を抵抗 `R1` を通して反転入力端子へ加える。出力端子から反転入力端子へは、`Rf` と `C` を並列に接続して帰還させる。

図2に、OPアンプで構成した反転形アクティブローパスフィルタの一般的な回路構成を示す。

![図2 反転形アクティブローパスフィルタ](../outputs/figures/pre_report_active_lowpass_circuit.svg)

図2 反転形アクティブローパスフィルタの回路構成。

回路の構成を文章で表すと、次のようになる。

```text
Vin -- R1 --+---- OPアンプの反転入力端子
            |
            +-- Rf --+
            |        |
            +-- C ---+---- Vout

OPアンプの非反転入力端子はGNDへ接続する。
OPアンプには正負電源を接続する。
```

理想OPアンプを仮定して理論式を求める。理想OPアンプでは、入力端子に電流が流れず、負帰還がかかっているとき反転入力端子と非反転入力端子の電位はほぼ等しい。非反転入力端子はGNDに接続されているため、反転入力端子の電位もほぼ0 Vである。これを仮想接地という。

反転入力端子の電位を0 Vとすると、入力抵抗 `R1` に流れる電流 `i1` は、

```math
i_1
=
\frac{v_{in}-0}{R_1}
=
\frac{v_{in}}{R_1}
```

である。OPアンプの入力電流は0であるため、この電流はすべて帰還インピーダンス `Zf` へ流れる。

帰還側には `Rf` と `C` が並列に接続されている。コンデンサのインピーダンスは、

```math
Z_C
=
\frac{1}{sC}
```

である。したがって、帰還インピーダンス `Zf` は、

```math
Z_f
=
R_f \parallel \frac{1}{sC}
```

```math
Z_f
=
\frac{R_f\cdot \frac{1}{sC}}
{R_f+\frac{1}{sC}}
```

となる。分母分子に `sC` を掛けると、

```math
Z_f
=
\frac{R_f}
{1+sR_fC}
```

である。

反転増幅回路では、出力電圧と入力電圧の関係は、

```math
\frac{v_{out}}{v_{in}}
=
-\frac{Z_f}{R_1}
```

である。したがって、

```math
H(s)
=
\frac{v_{out}}{v_{in}}
=
-\frac{1}{R_1}
\frac{R_f}{1+sR_fC}
```

```math
H(s)
=
-\frac{R_f}{R_1}
\frac{1}{1+sR_fC}
```

となる。これが反転形アクティブローパスフィルタの伝達関数である。

`s=jω` とおくと、周波数応答は、

```math
H(j\omega)
=
-\frac{R_f}{R_1}
\frac{1}{1+j\omega R_fC}
```

である。振幅特性は、

```math
|H(j\omega)|
=
\left|
-\frac{R_f}{R_1}
\frac{1}{1+j\omega R_fC}
\right|
```

である。抵抗値は正であり、負号は位相反転を表すだけなので、振幅では大きさを考えればよい。

```math
|H(j\omega)|
=
\frac{R_f}{R_1}
\frac{1}{|1+j\omega R_fC|}
```

複素数 `1+jωRfC` の大きさは、

```math
|1+j\omega R_fC|
=
\sqrt{1^2+(\omega R_fC)^2}
```

であるから、

```math
|H(j\omega)|
=
\frac{R_f}{R_1}
\frac{1}{\sqrt{1+(\omega R_fC)^2}}
```

となる。

低周波では `ωRfC << 1` である。このとき、

```math
1+(\omega R_fC)^2 \simeq 1
```

であるから、

```math
|H(j\omega)|
\simeq
\frac{R_f}{R_1}
```

となる。したがって、低周波では通常の反転増幅回路と同じ利得で信号を通す。

高周波では `ωRfC >> 1` である。このとき、

```math
\sqrt{1+(\omega R_fC)^2}
\simeq
\omega R_fC
```

であるから、

```math
|H(j\omega)|
\simeq
\frac{R_f}{R_1}
\frac{1}{\omega R_fC}
```

```math
|H(j\omega)|
\simeq
\frac{1}{\omega R_1C}
```

となる。したがって、周波数が高くなるほど利得が小さくなる。このため、この回路は低周波を通し、高周波を減衰させるローパスフィルタとして動作する。

カットオフ角周波数 `ωc` は、利得が低周波利得の `1/\sqrt{2}` 倍になる角周波数である。低周波利得は `Rf/R1` であるから、

```math
\frac{R_f}{R_1}
\frac{1}{\sqrt{1+(\omega_c R_fC)^2}}
=
\frac{1}{\sqrt{2}}
\frac{R_f}{R_1}
```

である。両辺を `Rf/R1` で割ると、

```math
\frac{1}{\sqrt{1+(\omega_c R_fC)^2}}
=
\frac{1}{\sqrt{2}}
```

となる。両辺を2乗すると、

```math
\frac{1}{1+(\omega_c R_fC)^2}
=
\frac{1}{2}
```

である。よって、

```math
2
=
1+(\omega_c R_fC)^2
```

```math
(\omega_c R_fC)^2
=
1
```

```math
\omega_c R_fC
=
1
```

```math
\omega_c
=
\frac{1}{R_fC}
```

となる。したがって、カットオフ周波数 `fc` は、

```math
f_c
=
\frac{\omega_c}{2\pi}
=
\frac{1}{2\pi R_fC}
```

である。

例として、

```math
R_1=10\,\mathrm{k\Omega}
```

```math
R_f=10\,\mathrm{k\Omega}
```

```math
C=0.01\,\mathrm{\mu F}
```

とする。このとき、

```math
C
=
0.01\,\mathrm{\mu F}
=
0.01\times 10^{-6}\,\mathrm{F}
=
1.0\times 10^{-8}\,\mathrm{F}
```

である。したがって、

```math
R_fC
=
(10\times 10^3)(1.0\times 10^{-8})
```

```math
R_fC
=
1.0\times 10^{-4}\,\mathrm{s}
```

となる。よって、

```math
f_c
=
\frac{1}{2\pi R_fC}
```

```math
f_c
=
\frac{1}{2\pi \times 1.0\times 10^{-4}}
```

```math
f_c
=
\frac{1}{6.283\times 10^{-4}}
```

```math
f_c
\simeq
1.59\times 10^3\,\mathrm{Hz}
```

```math
f_c
\simeq
1.59\,\mathrm{kHz}
```

である。また、低周波利得は、

```math
\left|\frac{R_f}{R_1}\right|
=
\frac{10\,\mathrm{k\Omega}}{10\,\mathrm{k\Omega}}
=
1
```

であり、dB表示では、

```math
20\log_{10}1
=
0\,\mathrm{dB}
```

となる。

位相特性も確認する。伝達関数は、

```math
H(j\omega)
=
-\frac{R_f}{R_1}
\frac{1}{1+j\omega R_fC}
```

である。負号は180度の位相反転を表す。また、分母 `1+jωRfC` の偏角は、

```math
\tan^{-1}(\omega R_fC)
```

である。したがって、位相は、

```math
\angle H(j\omega)
=
180^\circ-\tan^{-1}(\omega R_fC)
```

と表せる。低周波では `ωRfC` が十分小さいので、

```math
\tan^{-1}(\omega R_fC)\simeq 0^\circ
```

となり、位相は約180度である。カットオフ周波数では、

```math
\omega_c R_fC = 1
```

であるから、

```math
\tan^{-1}(1)=45^\circ
```

となり、位相は約135度である。高周波では `ωRfC` が大きくなり、

```math
\tan^{-1}(\omega R_fC)\to 90^\circ
```

となるため、位相は約90度に近づく。

図3に、上で計算した `R1=10 kΩ`, `Rf=10 kΩ`, `C=0.01 μF` の場合の理論周波数特性を示す。

![図3 反転形アクティブローパスフィルタの周波数特性](../outputs/figures/pre_report_active_lowpass_bode.png)

図3 挿入箇所: 反転形アクティブローパスフィルタの理論周波数特性。横軸は周波数、縦軸は利得および位相である。

このフィルタでは、信号として残したい周波数をカットオフ周波数より低くし、除去したいノイズ成分をカットオフ周波数より高く設定すると、ノイズ除去に利用できる。例えば、`fc` を約1.59 kHzとした場合、100 Hz程度の正弦波はほぼ通過し、10 kHz程度の高周波ノイズは減衰する。したがって、課題Cでノイズを付加した正弦波信号を扱う場合には、

```math
f_s < f_c < f_n
```

となるように、信号周波数 `fs`、カットオフ周波数 `fc`、ノイズ周波数 `fn` を設定するのが基本である。
