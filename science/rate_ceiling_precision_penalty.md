# The precision penalty near the three-level rate ceiling

[Repository overview](../README.md) · [Rate theorem](rate_precision_frontier.md) · [Verification](../verification/README.md#precision-penalty-near-the-three-level-ceiling)

In the clean complete-reset clock, an active qutrit can approach the three-level rate ceiling $J_3$. Its Fano factor then grows at least as the inverse deficit $1/(J_3-j)$. One coherent qutrit family attains this order. As a consequence, the resonant qubit is exactly optimal on an explicit interval that extends below $J_3$.

The mechanism is stationary occupation of the third level. A qutrit that approaches $J_3$ must weaken the coherent link to that level, while finite reverse bias keeps its stationary occupation positive. The long residence times increase the signed-count variance. The result holds at fixed $\Gamma$, $r$ and $B$, with the long-time limit taken for each clock before its coupling tends to zero.

## Uniform qutrit converse

Keep the original clean model with orthogonal complete-reset ports $a,b$, Hamiltonian centered to $\lVert H\rVert\le B$, forward jump rate coefficient $\Gamma$, and reverse ratio $0\lt r\lt1$. Set

```math
\kappa=\frac{\Gamma(1+r)}{4B^2},\qquad J_d=\frac{1-r}{2/\Gamma+(1+r)\kappa+(d-2)r(1/\Gamma+\kappa)}.
```

Let the active space be three-dimensional and let $c$ span the orthogonal complement of the ports. Write $P=P_a+P_b$, $h=\lVert PHc\rVert$, and $\eta=1-j/J_3$ for the relative rate deficit. The stationary state $\rho$ has populations $p_i$ and off-diagonal row strengths $s_i=\sum_{k\ne i}|\rho_{ik}|^2$. The [rate proof](rate_precision_frontier.md) gives $j=\Gamma(p_b-rp_a)>0$, $\rho\ge rp_a I$, $s_a,s_b\ge s_0=(j/(2B))^2$, and $(p_a-p_b)j/\Gamma=s_b+r s_a$. Define $e=p_c-rp_a\ge0$ and $u=p_a-p_b-\kappa j\ge0$. The trace and purity identities give

```math
\eta=e+\frac{1+2r}{1-r}u,\qquad (s_b-s_0)+r(s_a-s_0)=\frac{j}{\Gamma}u.
```

Positivity of $\rho-rp_a I$ gives $|\rho_{ic}|^2\le e$ for each port $i$. The stationary population derivative at each port has coherent magnitude $j$. Write the derivative as twice the real overlap of the off-diagonal row of $H$ and the appropriate conjugated coherence row, with a unit phase chosen for the signed imaginary part. Dividing the first row by $B$ and the second by $\sqrt{s_i}$ gives vectors of norm at most one and exactly one, respectively, with real overlap $\sqrt{s_0/s_i}$. Their squared distance is at most $2(1-\sqrt{s_0/s_i})\le 2(s_i-s_0)/s_i$. Bounding the $c$ component with $|v+w|^2\le2(|v|^2+|w|^2)$ and summing over both ports yields

```math
\begin{aligned}
h^2&\le\frac{4B^2}{s_0}\left[e+(s_a-s_0)+(s_b-s_0)\right]\\
&\le\frac{16B^4}{j^2}\left[1+\frac{j(1-r)}{\Gamma r(1+2r)}\right]\eta.
\end{aligned}
```

An active qutrit has $h\gt0$, so it cannot attain $J_3$ exactly. To bound its noise, let $T$ be the duration of a block from the state $P_a$ to the next positive tick, $M$ the number of intervening negative ticks, $q=\mathbb E(1-M)$ and $\mu=\mathbb E T=q/j$. Evolve the unnormalized survivor $\tau(t)$ with the full generator less the positive recycling term, thus retaining all negative ticks. Write $S(t)=\mathrm{tr}\tau(t)$, $f(t)=\tau_{cc}(t)$, $x(t)=P\tau(t)c$, $v=PHc$, and $a_0=\Gamma r/2$. The evolution has finite block moments by the [renewal proof](precision_bound.md#4-renewal-blocks-and-their-signed-rewards). Its off-diagonal equation is

```math
\dot x=\left[-i(H_P-H_{cc}I)-Q_P/2\right]x-i\left(v f-\tau_P v\right),\qquad Q_P=\Gamma(P_b+rP_a).
```

The source norm is bounded by $hS(t)$ using positivity of $\tau(t)$. The homogeneous propagator contracts in norm at rate at least $a_0$. Since $x(0)=0$, convolution and integration give $\int\lVert x(t)\rVert dt\le h\mu/a_0$. Also $|\dot f|\le2h\lVert x\rVert$ and $f(0)=0$. Therefore $0\le f(t)\le2h^2\mu/a_0$ and $\int f(t) dt=\mu p_c$, the latter by regenerative stationary occupation. For any nonnegative $f$ of area $m$ and height at most $K$, $2\int t f(t) dt\ge m^2/K$, since filling $[0,m/K]$ at height $K$ minimizes the first moment. It follows that

```math
\mathbb E T^2=2\int t S(t)\,dt\ge\frac{a_0\mu p_c^2}{2h^2}.
```

Use $X=T+M/j\ge T$, $\mathbb E X=1/j$, and the signed-count identity $F=(j^2\mathbb EX^2-1)/q$. The positive rate hazard is at most $\Gamma$, so $\mu\ge1/\Gamma$ and $q\ge j/\Gamma$. This gives

```math
F\ge\frac{j\Gamma r\,p_c^2}{4h^2}-\frac{\Gamma}{j},\qquad p_c\ge\frac{rj(1/\Gamma+\kappa)}{1-r}.
```

In particular, for rates approaching $J_3$ at fixed $\Gamma,r,B$, the qutrit Fano factor is $\Omega((J_3-j)^{-1})$. The occupancy of the nearly disconnected level remains positive. Its contribution to the second moment grows even as its coupling vanishes.

## Exact qubit interval

Take $j_0=(J_3+J_4)/2$, $C=(16B^4/j_0^2)[1+J_3(1-r)/(\Gamma r(1+2r))]$, $P_0=rj_0(1/\Gamma+\kappa)/(1-r)$, and $A_0=j_0\Gamma r P_0^2/(4C)$. The qutrit converse gives $F\ge A_0/\eta-\Gamma/j_0$ on $j\in[j_0,J_3)$. The exact qubit Fano factor in the [same-current comparison](rate_precision_frontier.md#4-exact-comparison-at-the-same-rate) is bounded above by $(1+r)/(1-r)$. Thus the qubit is exactly optimal for $j_\ast\lt j\le J_2$, where

```math
j_\ast=J_3\left[1-\min\left\{1-j_0/J_3,\ \frac{A_0}{(1+r)/(1-r)+\Gamma/j_0}\right\}\right]\lt J_3.
```

An active qutrit is excluded by its Fano factor between $j_\ast$ and $J_3$ and cannot attain $J_3$. The original dimension ceiling excludes dimensions at least four above $J_4$. At $\Gamma=B=1$, $r=1/2$, we get $J_3=2/13$, $J_4=8/63$, and $J_3-j_\ast\simeq1.138\times10^{-8}$. This conservative constant certifies the extension and may substantially understate the true interval.

## Tightness of the inverse-gap exponent

For small $t\gt0$, set $b_0=\Gamma/2$, $a_0=rb_0$, and $g^2=(B^2-t^2 b_0^2)/(1+t^2)$. Consider

```math
H(t)=\begin{pmatrix}0&g&tg\\g&0&i t b_0\\tg&-i t b_0&0\end{pmatrix}.
```

This has eigenvalues $0,\pm B$ and is active. In the basis with phase change $\mathrm{diag}(1,i,i)$, the no-tick generator on amplitudes is the real matrix

```math
G=\begin{pmatrix}-a_0&g&tg\\-g&-b_0&t b_0\\-tg&-t b_0&0\end{pmatrix}.
```

The integrated no-tick state $R(P_a)$ solves $G R(P_a)+R(P_a)G^{\mathsf T}=-P_a$. The spectator entry from the six real linear equations is

```math
R(P_a)_{cc}=\frac{g^2t^2}{2[(a_0+b_0)(a_0b_0+g^2)+t^2(a_0g^2+b_0^3)]}.
```

The [stationary identity](rate_precision_frontier.md#3-every-active-state-carries-stationary-weight) gives $p_c-rp_a=\Gamma(p_b-r^2p_a)R(P_a)_{cc}=O(t^2)$. The stationary port-to-spectator coherence equation yields $x=O(t)$ by the same strictly damped port matrix used above. Consequently the two-level stationary port equation has a residual $O(t^2)$ from the coupling to $c$ and the change $g-B=O(t^2)$. The isolated port generator has bounded inverse on the trace-zero subspace. Hence the port block equals its trace times the stationary state of the resonant qubit with Hamiltonian norm $B$ plus $O(t^2)$. Combining this with $p_c=rp_a+O(t^2)$ and unit trace gives $j=J_3+O(t^2)$. The uniform coupling bound and $h^2=t^2(g^2+b_0^2)$ then imply $J_3-j=\Theta(t^2)$.

The generator conditioned on no positive tick has a simple zero eigenvalue at $t=0$ for the spectator. The port generator killed at positive ticks is stable, and its cross coherences are strictly damped. The eigenvalue continues to $-\nu t^2+O(t^4)$ by sign symmetry under $c\mapsto-c$, with

```math
\nu=2\mathrm{Re}\left[v_0^\dagger(-G_P(0))^{-1}v_0\right]\gt0,\qquad v_0=(B,i b_0)^{\mathsf T},
```

where $G_P(0)=-iH_P(0)-Q_P/2$ uses the original complex basis. This follows by solving the first-order port coherence of the slow eigenmatrix and substituting it in the spectator population equation. Positivity of $\nu$ follows from strict accretivity of $-G_P(0)$ and its inverse. The corresponding resolvent $R_+$ has norm $O(t^{-2})$. Since $R_+(P_a)\ge0$ and its trace $\mu=q/j$ stays bounded as $j\to J_3\gt0$, we have $\mathbb E T^2=2\mathrm{tr}R_+^2(P_a)=O(t^{-2})$. The [geometric block count](precision_bound.md#4-renewal-blocks-and-their-signed-rewards) gives bounded $\mathbb E M^2$. Accordingly $F=O(t^{-2})$, and this family gives $F=\Theta((J_3-j)^{-1})$.

The [deterministic checks](../verification/README.md#precision-penalty-near-the-three-level-ceiling) compare direct counting cumulants and regenerative moments. The [source comparison](../references/related_work.md#8-rate-saturation-and-intermittency) explains how this result relates to three-level blinking and thermodynamic uncertainty bounds. The first possible precision crossover at lower rates remains open.
