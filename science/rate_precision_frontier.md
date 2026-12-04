# The fastest finite-affinity clocks

Fix the forward jump rate and the Hamiltonian bandwidth. Can a larger clockwork improve the precision of a fast signed tick record? In the [single-pair complete-reset model](model.md), a sufficiently high net tick rate requires the active clockwork to be two dimensional. Within that range a resonant two-level clock gives the exact precision frontier.

## 1. Model and theorem

Use orthogonal reset ports $|a\rangle,|b\rangle$, the counted jumps $J_+=\sqrt{\Gamma}|a\rangle\langle b|$ and $J_-=\sqrt{\Gamma r}|b\rangle\langle a|$, and a static Hamiltonian $H$. There are no additional channels. Fix $\Gamma>0$, $0\lt r<1$, and the centered norm budget $\min_{c\in\mathbb R}\lVert H-cI\rVert\le B$ with $B>0$. A scalar shift leaves the dynamics unchanged, so we use $\lVert H\rVert\le B$ below. Write $d$ for the dimension of the smallest $H$-invariant subspace containing both ports. The long-time limit is taken for each fixed clock. For a positive net rate $j$, write $F=D/j$ for the Fano factor of the signed count, with $D$ the variance growth rate.

Define
```math
\kappa=\frac{\Gamma(1+r)}{4B^2},\qquad
J_d=\frac{1-r}{2/\Gamma+(1+r)\kappa+(d-2)r(1/\Gamma+\kappa)}.
```

Every clock in this class has $j\le J_d$. A resonant two-level Hamiltonian of norm $B$ attains the global maximum $J_2$.

At a prescribed rate $J_3\lt j\le J_2$, the minimum Fano factor over all finite clockworks is
```math
F_{\min}(j)=\frac{1+r}{1-r}
-\frac{3(1-r)}{1+r}\,u(1-u),
\qquad
u=\frac{2j}{\Gamma(1-r)}.
```
Its reciprocal is the largest signed-count precision at that rate. A resonant two-level Hamiltonian attains it with an off-diagonal coupling chosen to give $j$.

For positive finite $r$, the interval is nonempty since $J_3\lt J_2$. The [precision penalty theorem](rate_ceiling_precision_penalty.md) extends this exact same-rate optimum below $J_3$. It shows that a qutrit approaching $J_3$ has diverging signed-count variance per net tick, even though an explicit family can approach the rate ceiling. The orthogonal-port restriction matters because coincident ports can give a difference of two Poisson counters without any Hamiltonian. The result applies to the effective reset model. The [thermal interface](thermodynamic_interface.md) gives the additional conditions for interpreting $-\log r$ as reservoir entropy per net tick.

A [separate extension](signed_restart_frontier.md) treats added nonunital Poisson restarts. An active qutrit can then exceed the clean three-level rate ceiling and beat the restarted qubit at the same signed rate.

## 2. Purity balance bounds the coherent current

Let $\rho$ denote the stationary occupation state of the active clock, with port populations $p_a=\rho_{aa}$ and $p_b=\rho_{bb}$. One may take the normalized mean occupation of a regenerative positive-tick block. For each observable, the expected change across the block is zero because both endpoints have the same reset state. Integrating its exact generator equation up to the terminal positive tick therefore gives stationarity of the mean occupation. The expected net reward divided by the mean duration gives $j=\Gamma(p_b-rp_a)$.

For $i=a,b$ put $s_i=\sum_{\ell\ne i}|\rho_{i\ell}|^2$ in an orthonormal basis containing both ports. The Hamiltonian preserves purity. In the trace pairing with $\rho$, the forward dissipator contributes $\Gamma[p_ap_b-(p_b^2+s_b)]$ and the reverse one contributes $\Gamma r[p_ap_b-(p_a^2+s_a)]$. Thus stationarity gives
```math
(p_a-p_b)\frac{j}{\Gamma}=s_b+r s_a.
```
The coherent contribution to the two port-population derivatives must have magnitudes $j$, since the dissipators supply $j$ at port $a$ and remove $j$ at port $b$. At each port the commutator and the Cauchy–Schwarz inequality give
```math
j\le
2\left(\sum_{\ell\ne i}|H_{i\ell}|^2\right)^{1/2}\sqrt{s_i}
\le 2B\sqrt{s_i}.
```
Substitution yields $p_a-p_b\ge \kappa j$. Together with $p_b-rp_a=j/\Gamma$ this implies
```math
(1-r)p_a\ge j(1/\Gamma+\kappa),\qquad
(1-r)(p_a+p_b)\ge j\,[2/\Gamma+(1+r)\kappa].
```

## 3. Every active state carries stationary weight

Let $\mathcal L_0$ be the generator conditioned on neither tick, and $\mathcal R=(-\mathcal L_0)^{-1}$ its integrated evolution on the active space. Its stability and complete positivity follow from the [no-count argument](precision_bound.md#1-active-subspace-and-eventual-absorption). Since $\mathcal L_0(I)=-\Gamma(P_b+rP_a)$,
```math
I=\Gamma\mathcal R(P_b+rP_a).
```
Stationarity expresses $\rho$ as the integrated reinjection from the two resolved jumps:
```math
\rho=\Gamma\mathcal R(p_bP_a+r p_a P_b)
=r p_a I+\Gamma(p_b-r^2p_a)\mathcal R(P_a)\ \ge\ r p_a I.
```
The last coefficient is nonnegative because $p_b-rp_a=j/\Gamma>0$. Every unit vector orthogonal to the ports therefore contributes at least $r p_a$ to the stationary trace. This gives
```math
1\ge p_a+p_b+(d-2)r p_a.
```
Inserting the two population bounds proves $j\le J_d$. This occupation cost follows from eventual reinjection in the active subspace. Adding a completely disconnected sector does not change $d$. A weakly coupled sector can have a long relaxation time, so its contribution cannot be inferred by setting its coupling to zero before taking the stationary limit.

## 4. Exact comparison at the same rate

Fix $J_3\lt j\le J_2$. Because $J_d\le J_3$ for $d\ge3$, only $d=2$ can realize this rate. After removing a scalar and changing the phases of the ports, any two-level Hamiltonian has the form
```math
H=\begin{pmatrix}\delta/2&g\\ g&-\delta/2\end{pmatrix},
\qquad g>0,\qquad g^2+\delta^2/4\le B^2.
```
Positive current requires $g>0$. Let $\chi$ be a real counting field, so recycling for a positive or negative tick acquires a factor $e^\chi$ or $e^{-\chi}$. Weighting trajectories by $e^{\chi N(t)}$ gives this tilted evolution by conditioning over an infinitesimal time step. At zero counting field the trace-zero Bloch matrix consists of a real antisymmetric Hamiltonian term and a strictly negative dissipative diagonal with rates $h,h,2h$, where $h=\Gamma(1+r)/2$. Its eigenvalues therefore have negative real parts. The isolated analytic eigenvalue $\lambda(\chi)$ continuing the stationary eigenvalue governs the long-time cumulants and gives $j=\lambda'(0)$ and $D=\lambda''(0)$.

[Menczel et al.](../references/README.md#mlbf21) give the two-level counting statistics in rotating-frame variables. Here a direct reduction exposes how to compare different Hamiltonians at the same signed rate. For $\lambda$ near zero, eliminating the two coherence coordinates in the eigenvalue equation introduces the symmetric coherent exchange
```math
k(\lambda)=\frac{2g^2(\lambda+h)}{(\lambda+h)^2+\delta^2}.
```
The population equations have diagonal coefficients $\lambda+\Gamma r+k(\lambda)$ and $\lambda+\Gamma+k(\lambda)$ and opposing transfer coefficients $\Gamma e^\chi+k(\lambda)$ and $\Gamma r e^{-\chi}+k(\lambda)$. Their determinant gives
```math
0=\lambda^2+\lambda[S+2k(\lambda)]
+k(\lambda)[S-\Gamma e^\chi-\Gamma r e^{-\chi}],
\quad S=\Gamma(1+r).
```
Set $W=\Gamma(1-r)$, $k_0=k(0)$ and $C=S+2k_0$. Implicit differentiation at $\chi=0$ gives
```math
j=\frac{W k_0}{C},
\qquad
F=\frac{S}{W}-\frac{2j}{C}
+\frac{2k'(0)(W-2j)}{C}.
```
Holding $j$ fixed is equivalent to holding $k_0$ fixed because $j=W k_0/(S+2k_0)$ increases strictly in $k_0$. Moreover,
```math
k'(0)=\frac{k_0}{h}\frac{\delta^2-h^2}{\delta^2+h^2}
\ \ge\ -\frac{k_0}{h},
```
with equality at resonance. Since $W-2j>0$, the resonant clock minimizes $F$ at fixed $j$. For fixed $k_0$ it also uses the smallest $g$: at resonance $g^2=k_0 h/2$, whereas any detuning multiplies this square by $1+\delta^2/h^2$. This guarantees a feasible resonant comparator under the same norm budget. The maximal resonant coupling $B$ gives
```math
j=\frac{\Gamma(1-r)}{2+\Gamma^2(1+r)^2/(4B^2)}=J_2.
```
As the resonant coupling increases from zero to $B$, its rate increases continuously from zero to $J_2$. Substituting $k'(0)=-k_0/h$ and $u=2k_0/C$ gives the stated frontier.

## 5. A precision bound at every rate

For comparison, the [bounded-hazard accuracy–resolution argument](../references/README.md#mes23) can also bound the signed process at every positive rate. In a positive-tick block write $T$ for its duration, $M$ for its number of reverse ticks and $q=\mathbb E(1-M)$. Insert a deterministic pause of length $1/j$ immediately after each reverse tick. In the paused process the block duration is $X=T+M/j$, and $\mathbb EX=1/j$. The conditional intensity of a positive tick is at most $\Gamma$ in active time and zero during a pause. Averaging over the past conditional on survival preserves this upper bound for the hazard of $X$.

Let $E$ be exponential with unit rate, and write $X$ as the generalized inverse of its integrated hazard applied to $E$. The bound on the hazard implies that the inverse increases by at least $(v-u)/\Gamma$ between input values $u\lt v$. For independent copies this yields $\mathrm{Var}(X)\ge1/\Gamma^2$. Because $1-M-jT=1-jX$, the [renewal variance formula](precision_bound.md#4-renewal-blocks-and-their-signed-rewards) gives $F=j^2\mathrm{Var}(X)/q$. Integrated reciprocity gives $q\le1-r$. Hence
```math
\mathcal P\le(1-r)\left(\frac{\Gamma}{j}\right)^2.
```
This all-rate envelope and the [affinity-only ceiling](precision_bound.md) also apply to the baseline complete-reset model with nonorthogonal ports. The sharp high-rate theorem uses the additional orthogonal-port and Hamiltonian-budget constraints. Its dimension exclusion degenerates as $r$ tends to zero, when population no longer has the same stationary floor.

The [verification](../verification/README.md#rate-and-precision-frontier) computes the steady state and count response directly from the full generator, independently of the two-level determinant reduction.
