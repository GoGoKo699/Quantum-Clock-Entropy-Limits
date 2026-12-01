# Signed clocks with hidden Poisson restarts

[Finite-affinity frontier](rate_precision_frontier.md) · [Model](model.md) · [Restart accounting](https://github.com/GoGoKo699/Quantum-Clock-Restart-Limits/blob/main/science/signed_restart_accounting.md)

A clock with three active levels can outperform the best two-level clock at the same positive signed current when both have an unobserved Poisson restart. The restart can also let a qutrit sustain positive current where no qubit can. Both comparisons fix the same jump coefficients, centered Hamiltonian norm budget and restart channel.

## Model and observation

Take orthogonal ports $a,b$, counted jump maps $\mathcal J_+(X)=\Gamma P_a\operatorname{tr}(P_bX)$ and $\mathcal J_-(X)=\Gamma r P_b\operatorname{tr}(P_aX)$, and $r=e^{-\Sigma}\in(0,1)$. The centered Hamiltonian budget is $(\lambda_{\max}(H)-\lambda_{\min}(H))/2\le B$. The intrinsic total jump effect is $\Gamma(P_b+rP_a)\le\Gamma I$. The imposed fault process adds $\gamma[P_a\operatorname{tr}(X)-X]$, with its own fixed rate $\gamma\ge0$, resets the whole state, and contributes zero to the count.

Write $\mathcal L$ for the complete generator at zero counting field. The observable is $N=N_+-N_-$, with stationary mean and variance rates $j,D$ and Fano factor $F=D/j$ for $j>0$. The counting-field generator is
```math
\mathcal L_\chi=\mathcal L+(e^\chi-1)\mathcal J_++(e^{-\chi}-1)\mathcal J_-.
```
All waits elapse under $\mathcal L_\chi$. In the equivalent positive-tick renewal description, each block has its full duration $T$ and net reward $Y=1-M$, where $M$ includes every reverse tick between successive positive ticks. Then $j=\mathbb EY/\mathbb ET$ and $D=\mathbb E[(Y-jT)^2]/\mathbb ET$. The [companion account](https://github.com/GoGoKo699/Quantum-Clock-Restart-Limits/blob/main/science/signed_restart_accounting.md) gives the block transform and shows how interrupted attempts contribute to both $T$ and $M$.

For $\gamma>0$, on trace-zero operators the restart acts as $-\gamma I$. The nominal Lindblad generator has spectrum in the closed left half-plane, so there is a unique stationary state and a gap of at least $\gamma$ in real part on that subspace. Here and below $\gamma=0$ uses the clean active sector. Define $A=\mathcal J_+-\mathcal J_-$, $Q=\mathcal J_++\mathcal J_-$ and $\mathcal M=\mathcal L+P_a\operatorname{tr}$. Differentiating the normalized stationary eigenbranch of $\mathcal L_\chi$ yields
```math
\rho=\mathcal M^{-1}P_a,\qquad j=\operatorname{tr}(A\rho),\qquad
X=\mathcal M^{-1}(j\rho-A\rho),\qquad D=\operatorname{tr}(Q\rho+2AX).
```
The right-hand side in the response equation has trace zero, so $\operatorname{tr}X=0$. The normalization makes this an ordinary finite linear solve. The verifier evaluates it exactly at the witness and compares it with full-block renewal moments.

## Best admissible qubit at fixed current

Let $V=\Gamma r$, $S=\Gamma+V$, $W=\Gamma-V$, and $h=S/2+\gamma$. Up to an energy shift and a port rephasing, a qubit Hamiltonian has detuning $\delta$ and coupling $g>0$, with $g^2+\delta^2/4\le B^2$. Eliminating the two coherences from the eigenvalue equation gives an exchange kernel
```math
k(\lambda)=\frac{2g^2(\lambda+h)}{(\lambda+h)^2+\delta^2}.
```
In the remaining two population equations the diagonal coefficients are $\lambda+V+k(\lambda)$ and $\lambda+\Gamma+\gamma+k(\lambda)$. The opposing transfer coefficients are $\Gamma e^\chi+\gamma+k(\lambda)$ and $V e^{-\chi}+k(\lambda)$. Thus the stationary eigenbranch satisfies
```math
0=\lambda^2+\lambda[S+\gamma+2k(\lambda)]
+\gamma V(1-e^{-\chi})+k(\lambda)(S-\Gamma e^\chi-Ve^{-\chi}).
```
Its first two derivatives, with $k_0=k(0)$ and $C=S+\gamma+2k_0$, are
```math
j=\frac{Wk_0-\gamma V}{C},\qquad
D=\frac{Sk_0+\gamma V-2j^2+2j(W-2j)k'(0)}{C}.
```
The current increases strictly with $k_0$. A feasible positive $j$ has $W-2j>0$ and fixes $k_0=[j(S+\gamma)+\gamma V]/(W-2j)$. At that $k_0$,
```math
k'(0)=\frac{k_0}{h}\frac{\delta^2-h^2}{\delta^2+h^2}\ \ge -\frac{k_0}{h},
\qquad
g^2=\frac{h k_0}{2}\left(1+\frac{\delta^2}{h^2}\right).
```
Since the coefficient of $k'(0)$ in $D$ is positive, resonance minimizes $D$ and uses the least bandwidth. Write $D_2^\star(j)$ for the result of setting $k'(0)=-k_0/h$. The matching qubit exists exactly when $0<j\le J_2^\gamma$, where
```math
J_2^\gamma=\frac{W k_{\max}-\gamma V}{S+\gamma+2k_{\max}},
\qquad k_{\max}=\frac{2B^2}{h}.
```
This reduces to the [clean two-level result](rate_precision_frontier.md#4-exact-comparison-at-the-same-rate) at $\gamma=0$.

## Exact witness

Set $\Gamma=B=1$, $r=4/5$, $\gamma=1/25$, zero diagonal, and take $H_{ab}=19/20$, $H_{ac}=1/20$, $H_{bc}=3i/20$ with Hermitian adjoints. Its centered norm squared is $371/400$. Both devices reach
```math
j=\frac{1690471}{30143105},\qquad g_{\rm res}^2=\frac{95763581}{132383950}.
```

| Device | Variance rate $D$ | Fano factor $F$ | Precision $1/F$ |
|---|---|---|---|
| Qutrit | 0.5366561411 | 9.5692161596 | 0.1045017673 |
| Best matched qubit | 0.5652391849 | 10.0788857670 | 0.0992173166 |

The qutrit raises signed-count precision by 5.32614%. Its current exceeds the clean three-level ceiling $J_3=20/397$ at these intrinsic budgets and affinity. At every $\gamma>0$, one can embed a resonant qubit into any larger dimension with the extra levels initially decoupled. Weak edges then make those levels active, with an arbitrarily small adjustment to fit the bandwidth budget. Continuity of the restarted stationary state implies that the higher-dimensional currents approach the qubit ceiling. Thus no strictly smaller dimension-dependent ceiling below $J_2^\gamma$ can exclude higher active dimensions as in the clean problem.

## Fixed magnitudes and arbitrary loop phase

Retain the three magnitudes and put $H_{bc}=(3/20)e^{i\phi}$, where $\phi=\arg(H_{ab}H_{bc}H_{ca})$. All phases are feasible. Indeed $\operatorname{tr}H=0$, $\operatorname{tr}H^2=2(371/400)$, and the centered norm squared is $371/400-3\lambda_{\rm mid}^2/4$. Complex conjugation of the density dynamics sends $H$ to $-H^\ast$ (entrywise conjugation here). Rephasing the $b,c$ basis vectors by minus one then sends $\phi$ to $\pi-\phi$ with all observed jump maps and the reset unchanged. The comparison depends only on $s=\sin\phi$.

For any $r,\gamma,s$, form $\mathcal M$ in the real Hermitian coordinates
$(aa,bb,cc,\Re ab,\Im ab,\Re ac,\Im ac,\Re bc,\Im bc)$, and evaluate the preceding rate and response formulas. The **exact gain region for this family** is
```math
0<j_3(r,\gamma,s)\le J_2^\gamma(r),\qquad
D_2^\star(j_3;r,\gamma)-D_3(r,\gamma,s)>0.
```
The test is algebraic. In particular, the characteristic determinant in $z=e^\chi$ has only the powers $z^{-1},1,z$ because each counted recycling map has rank one. Along a rational parameter slice its needed coefficients are polynomials of degree at most nine. For a phase slice the same bound follows from invariance under flipping $\cos\phi$: reduce each even power of cosine using $\cos^2\phi=1-s^2$. The verifier extracts the five determinant derivatives entering $j,D$, reconstructs them by exact polynomial interpolation on each slice, then isolates real roots and checks signs. The displayed endpoints are rounded roots.

| Phase | Restart interval at $r=0.8$ | Reverse-ratio interval at $\gamma=0.04$ |
|---|---|---|
| $-\pi/2$ | $(0.02014774,\ 0.32999234)$ | $(0.73491717,\ 0.97143316)$ |
| $0,\pi$ | $(0.02046367,\ 0.34848850)$ | $(0.73190936,\ 0.97896201]$ |
| $+\pi/2$ | $(0.02075952,\ 0.36715279)$ | $(0.72980577,\ 0.93920444]$ |

At each lower endpoint the two variances agree. At the upper restart endpoints and at the upper reverse-ratio endpoint for $-\pi/2$, the signed current vanishes. The other upper reverse-ratio endpoints are bandwidth saturation of the matched qubit. Affinity endpoints follow from $\Sigma=-\log r$ with the sense of the interval reversed.

At $r=4/5,\gamma=1/25$ every phase gives a feasible strict improvement. The variance gap increases with $s$, from about $0.01421356$ to $0.02858304$. Closer to onset, at $r=4/5,\gamma=0.02045$, only $s<-0.04865411\ldots$ improves. At $r=39/40,\gamma=1/25$, the matched-rate gain requires $-0.57921561\ldots<s\le 0.10305875\ldots$, from positive current and comparator feasibility. At $r=19/20,\gamma=1/10,\phi=\pi/2$, the qutrit reaches $j=52883/31215130>0$ and the qubit ceiling is $-17/49630<0$. This is a separation in attainable rate. The gain region can even become disconnected along a restart slice. At $r=0.9,\phi=\pi/2$, gain occurs on approximately $(0.00376909,0.09441869]$ and $[0.18851540,0.19396277)$. Between the two intervals the qutrit has positive current above the qubit ceiling.

![Three parameter slices showing the matched-rate gain and the qubit feasibility boundary](figures/signed_restart_gain.png)

## Weak third-level couplings

The weak-coupling question fixes a positive-current qubit with $g_0<B$ first. Hold $\gamma>0$, use $H_{ac}=\varepsilon$, $H_{bc}=3\varepsilon e^{i\phi}$, and adjust $H_{ab}$ smoothly to keep its current $j_0$ fixed. The adjustment exists since the resonant qubit current is strictly increasing in $g_0>0$. Equivalently, to second order compare the qutrit at $H_{ab}=g_0$ to a resonant qubit at the qutrit's perturbed current.

Write $j=j_0+\varepsilon^2 j_2+O(\varepsilon^4)$, $D=D_0+\varepsilon^2 d_2+O(\varepsilon^4)$ before the adjustment. Odd powers vanish under rephasing $c$ by minus one. The leading matched Fano difference is $10\varepsilon^2 C(\phi)$, where
```math
C(\phi)=\frac{d_2-D_2^{\star\prime}(j_0)j_2}{10j_0}
       =C_0+C_1\sin\phi.
```
The coefficient is quadratic in the spectator couplings. Rephasing either single-edge direction removes its phase, and the $\phi\mapsto\pi-\phi$ symmetry removes the cosine from the mixed term. Evaluate the two orientations to recover $C_0,C_1$. The verifier differentiates the stationary and count-response linear solves by the rule $(\mathcal M_0+\varepsilon A)^{-1}=\mathcal M_0^{-1}-\varepsilon\mathcal M_0^{-1}A\mathcal M_0^{-1}+\cdots$, with $A$ in this expansion the spectator Hamiltonian commutator.

At $g_0=17/20,r=4/5,\gamma=1/25$, $j_0=6473/115490$ and
```math
C(\phi)=-14.137466615959-17.327738947750\sin\phi.
```
There is a strict leading-order gain for $\sin\phi>-0.815886403794$, and a strict leading-order loss for the reverse inequality. The two equality phases require higher-order analysis. In particular, both real directions $\phi=0,\pi$ improve, $+\pi/2$ improves, and $-\pi/2$ worsens the Fano factor near the embedded qubit. The finite-amplitude result at the same $r,\gamma$ gains at all of these phases.

| Phase | Local gain onset in $\gamma$ at $r=0.8$ | Local gain onset in $r$ at $\gamma=0.04$ |
|---|---|---|
| $+\pi/2$ | 0.02893896 | 0.75543557 |
| $0,\pi$ | 0.03363865 | 0.77658910 |
| $-\pi/2$ | 0.04209937 | 0.80706545 |

Here $C<0$ above each threshold while $j_0>0$, up to $\gamma=0.30083287\ldots$ or $r=0.97237803\ldots$, respectively. The matrix expansion assumes positive $\gamma$; the clean spectator limit at zero restart can have a singular stationary response.

## Reproduction and scope

```bash
python verification/verify_signed_restart.py --certify
python verification/check_weak_coupling.py
python verification/plot_signed_restart.py science/figures/signed_restart_gain.png
```

These results compare a specified qutrit family and a local spectator perturbation to the exact two-level optimum at the same signed rate under the stated effective resources. The optimal frontier over general three-level or larger Hamiltonians remains open. The affinity is the log ratio of the intrinsic marked pair. Charging physical entropy or work for the separate reset mechanism would require its implementation. The clean qubit statistics build on [Menczel et al.](https://arxiv.org/abs/2104.12712); the hidden-restart counting framework follows [Perfetto, Carollo and Lesanovsky](https://doi.org/10.21468/SciPostPhys.13.4.079).
