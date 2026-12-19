# What can normal-force measurements tell us about charge-induced friction?

## Scope and main claims

Consider an insulating contact with a fixed retained free-charge pattern, passive dielectric relaxation in a gap, and an independently calibrated dry shear law on a mechanically separate bearing region. The following is an identifiability result under these assumptions. It addresses the alternative in PC-4994 asking which extra measurements determine the friction increment. Quantities refer to steady sliding relative to a matched neutralized control.

1. Even known free-charge maps, load, real area, static polarizability and **exact normal attractions at any finite set of speeds chosen in advance** can leave a strictly positive ambiguity in the excess sliding force.
2. One additional scalar phase-sensitive electrical measurement at the target speed suffices if the normal attraction is known there. The measurement can use a traveling electric excitation with no sliding. A phase-insensitive alternative estimates the increment from normal attraction alone. Its optimal worst-case absolute error over spectra decreases as $\exp[-\Theta(\sqrt n)]$ for $n$ exact, freely chosen speed samples, with explicit bounds and a noise estimate.
3. The result uses a particular passive constitutive class. It assumes no gas discharge and no change in the intrinsic interfacial shear law. It is not a fit to friction experiments or a statement that dielectric drag dominates in specific materials.

## Forward calculation

A rigid insulating slider bears a sinusoidal retained charge stripe with in-plane wavenumber $k>0$ normal to the stripes. The charge pattern translates with the slider in the wavevector direction. One may add uniform opposite retained charges on the two bodies, giving a known constant attraction $N_b$ and no direct lateral force. Assume a planar interaction area, an integer number of periods, and negligible edges. A separate set of stiff load-bearing pads keeps the electrical gap $d$ fixed. Real contact area, preparations and applied normal load $L$ agree in all comparisons. The pads support the external load plus the electrostatic attraction. These are idealized, rigid load-sharing assumptions.

The lower body's **bound** polarization can lag behind the translating field. The retained maps here include all free charge, not the induced bound polarization or its phase. In a homogeneous quasistatic gap a harmonic of the electrostatic potential has gap dependence proportional to $e^{-kd}$, from Laplace's equation. Use two orthogonal real polarizable modes, cosine and sine. For slider position $X$ set

$$
b=(\cos kX,\sin kX),\qquad g=g_0 e^{-kd}.
$$

Absorb static mode susceptibility, area, and charge amplitude into $g_0$, with $g^2$ in units of energy. For a distribution $P$ of positive finite relaxation times let the energy and relaxation law be
$$
U=\int [|q_\tau|^2/2-g q_\tau\cdot b]dP(\tau),\qquad
\tau\dot q_\tau+q_\tau=g b.
$$
Take $P$ to have total mass one. Each mode is passive since its contribution to the energy derivative at fixed $X,d$ is $-\tau|\dot q_\tau|^2$. Positive finite mixtures alone suffice for every counterexample below. The static susceptibility and gap-dependent static force are independent of the mixture. Such internal modes are a reduced linear dielectric model, without free charge transfer. The energy is additive to the known uniform term.

At $X=vt$, $v>0$, let $Jb=(-\sin kX,\cos kX)$ and $x=kv\tau$. The periodic response is
$$
q_\tau=g(b-xJb)/(1+x^2).
$$
The force on the moving body is the negative partial derivative of $U$ holding the internal coordinates fixed. Differentiating in $d$ gives attraction and differentiating in $X$ gives a force opposing the motion. Write $C=kg^2>0$ for the static patterned attraction. At a scaled speed $sv$ the normalized patterned normal attraction is $N(s)$, and at $v$ the normalized direct drag is $D$, where
$$
N(s)=\int \frac{dP}{1+s^2x^2},\qquad
D=\int \frac{x}{1+x^2}dP.
$$
Indeed $v C D=\int\tau|\dot q_\tau|^2 dP$. This is steady dissipation even for a perfectly frozen retained pattern.

For calibrated coefficient $\mu$ on fixed-area pads the neutral force is $\mu L$ and the predicted excess is
$$
\Delta F=\mu[N_b+C N(1)]+ C D.
$$
The first term comes from the extra normal load. The second is dielectric dissipation per distance. Contributions from area growth and gas discharge are separately zero by construction. If an independent constitutive calibration gives a nonlinear dry force $F_{\rm dry}(L,A)$ and area data are available, the load term can instead be the increment at the neutral area, followed by the area increment at the new load. The arguments for $D$ are unchanged if those terms are known and decoupled. No inference of unknown area or discharge effects from retained charge is intended.

## An ambiguity and a minimal extra observable

Put $y=1/(1+x^2)$. At a fixed measured $N(1)=u$ in $(0,1)$,
$$
0 < D \le \sqrt{u(1-u)}.
$$
The upper bound follows by concavity of $\sqrt{y(1-y)}$ and is attained by one relaxation time. The infimum is zero by mixing values of $y$ close to 0 and 1 with mean $u$. Thus even the in-phase attraction over a full range of gaps at the target speed need not identify the drag. For this one harmonic, varying $d$ changes only the factor $C$.

A stronger finite example uses the five speed ratios $1/4,1/2,1,2,4$. Set $x_i=4^i$ for $-3\le i\le 3$, $z_i=x_i^2$, and
$$
b_i=\frac{\prod_s(1+s^2z_i)}{\prod_{j\ne i}(z_i-z_j)}.
$$
The normalized positive and negative parts of these weights are two probability measures on relaxation times $\tau_i=x_i/(kv)$. Their static and all five normal data agree exactly. Indeed $\sum_i p(z_i)/\prod_{j\ne i}(z_i-z_j)=0$ for every polynomial of degree at most five by Lagrange interpolation. Use this first for the numerator and then with each factor canceled. The two $D$ values lie respectively between 0.04918 and 0.04919, and between 0.07314 and 0.07315 by rational arithmetic. Thus the force difference exceeds $0.02395 C$ with unchanged mechanical properties, retained free-charge maps and measured normal attractions.

One phase-sensitive scalar resolves this ambiguity. At the same gap apply the same traveling harmonic at angular frequency $kv$ with the patterned source replaced by a calibrated electrical drive. The quadrature component
$$
-\frac1g\left\langle Jb\cdot\int q_\tau\,dP\right\rangle_{\rm period}=D
$$
is a single loss-channel reading of the induced polarization, equivalently available from the drive's cycle-averaged excess real power after subtracting backgrounds and dividing by $v C$. The latter follows from the same passive energy balance with $g b$ imposed electrically. No measurement of tangential mechanical force is required. This statement assumes linear response and transfer of the dielectric kernel between the electrical and sliding tests. In the information sense of the number of additional scalar readings, given $N(1)$ and the other calibrations, one suffices and zero fails. Without the normal datum the in-phase response is also needed to use the displayed force decomposition.

## Recovery from a finite number of normal measurements

Let $e_n$ be the infimum worst-case absolute error for $D$, over all choices of $n$ positive speed ratios specified in advance and all estimators of the resulting normal data. The static normalization is known. There is no assumed finite bound on the number of relaxation times and no known compact interval containing all relaxation times. The following bounds apply for $m\ge1$:
$$
e_n\ge \tfrac12 e^{-\pi\sqrt{n+1}},\qquad
e_{2m}\le \frac{2q}{1-q}
+\frac{2h}{\pi}\frac{e^{-T}}{(1-e^{-h})(1-e^{-2T})},
\quad h=\pi/\sqrt m,\quad q=e^{-\pi^2/h},\quad T=(m+1/2)h.
$$
For the full excess force one may add $N(1)$ to the upper construction and multiply the error by $C$. The same lower bound multiplied by $C$ applies to estimators given $n$ readings including $N(1)$, since its load term can then be subtracted exactly.

### Lower bound, including nonlinear estimation

Fix the speed ratios $s_j$. Write $f(x)=x/(1+x^2)$ and let $V$ be the span of 1 and the observation kernels $(1+s_j^2 x^2)^{-1}$. The minimax error equals the uniform distance from $f$ to $V$ on $0<x<\infty$. Each function in $V$ gives a linear estimator with at most its uniform error. To see the converse, take a finite test grid. By the duality of distance to a subspace in the finite dimensional maximum norm, a signed vector of unit 1-norm annihilates the sampled span and pairs with the sampled $f$ to give this distance when it is positive. This follows by extending the norm-one functional on the one dimensional quotient direction. Its positive and negative parts each have mass $1/2$ since 1 is in the span. Doubling each part gives probability measures with identical data and target separation twice the distance. No nonlinear estimator can distinguish them. The finite-grid distances approach the uniform distance on a sequence of nested grids dense in the positive axis. Start with enough points for the evaluations on a basis of $V$ to have full column rank, which is possible by linear independence. The coefficients of best approximants are then bounded by their errors on those fixed points. A convergent subsequence and continuity give the claim. This argument uses no atom at zero or infinity.

For $r\in V$ with positive uniform error $E<1/2$, write $(1+x^2)r(x)=P_0(x)/Q(x)$ with even polynomials of degrees at most $2n+2$ and $2n$ respectively and $Q>0$ on the positive axis. Exact equality is impossible by evenness and the polynomial identity principle. Set
$$
A(x)=P_0(x)-xQ(x),\qquad a=2E.
$$
For $a\le x\le1/a$,
$$
|P_0(x)/Q(x)-x|/x \le E(x+1/x)\le a\max(x,1/x)\le1.
$$
Hence $|A(x)/A(-x)|\le a\max(x,1/x)$. Integrating the negative log of the right-hand side against $dx/x$ on that interval gives $\log^2(1/a)$.

Factoring $A$ over the complex numbers, each nonzero root $z$ contributes at most
$$
\int_0^\infty\log\frac{x+|z|}{|x-|z||}\,\frac{dx}x
=4\sum_{j\ge0}\frac1{(2j+1)^2}=\frac{\pi^2}{2}
$$
to the integral of $-\log|A(x)/A(-x)|$. This follows from the triangle inequalities, scaling, inversion on $(1,\infty)$ and the log series. Zeros at the origin contribute nothing and isolated log singularities are integrable. There are at most $2n+2$ roots. Consequently $\log^2(1/a)\le(n+1)\pi^2$, as claimed. If $E\ge1/2$ the lower bound already holds.

### Reciprocal speeds and a noise bound

For any positive $h$ take $t_j=(j+1/2)h$, $0\le j<m$. Use the estimator
$$
\widehat D=\frac h\pi\sum_{j=0}^{m-1}\frac{N(e^{-t_j})-N(e^{t_j})}{\sinh t_j}.
$$
At a single $x=e^u$ the summand before the $h/\pi$ factor becomes
$$
f(x)[\operatorname{sech}(u+t_j)+\operatorname{sech}(u-t_j)].
$$
This follows directly by subtraction. Integration in $t$ over $(0,\infty)$ of the same expression yields $\pi f(x)$. For infinitely many midpoints the two terms make a periodized lattice sum. The Fourier transform $\int_{\mathbb R}e^{-i\omega u}\operatorname{sech}u\,du=\pi/\cosh(\pi\omega/2)$ follows by shifting the contour by $i\pi$ past the single pole at $i\pi/2$. Thus the $h/\pi$ normalized periodization has constant coefficient 1 and nonzero Fourier coefficients of magnitude $\operatorname{sech}(\pi^2 l/h)$ at integer indices $l\ne0$, as also follows by integrating the translated sum over one period. The midpoint shift only changes phases. Since $f\le1/2$, the uniform aliasing error is at most $2q/(1-q)$.

For the discarded terms bound each normal difference by 1 and use $1/\sinh t=2e^{-t}/(1-e^{-2t})$. Summing the geometric upper bound gives the stated second term. All estimates are uniform and hence survive arbitrary mixtures. Taking $h=\pi/\sqrt m$ proves the claimed order. This does not determine the optimal constant in the exponent.

If the normalized readings each have absolute error at most $\delta$, add
$$
\frac{2h\delta}{\pi}\sum_{j=0}^{m-1}\frac1{\sinh t_j}
\le \frac{2\delta}{\pi}\left[2+\log(2m-1)\right].
$$
The inequality uses $\sinh t\ge t$ and compares the terms after the first to an integral. The explicit speed span $[v e^{-t_{m-1}}, v e^{t_{m-1}}]$ can be demanding. Reducing $h$ or $m$ to stay in an available span changes the error bound. A broad sweep assumes that the free pattern, gap and relaxation law stay fixed. In particular it is not justified by a measured net charge alone.

## Further scope

For several uncoupled stripes with parallel wavevectors and different wavenumbers, sum their static patterned attractions into $C$. Weight each relaxation distribution by its fraction of $C$ and push it forward by its own $x=kv\tau$. Orthogonality of distinct spatial harmonics and the same derivative factor $k$ for normal and tangential forces give exactly the same two kernels. In contrast oblique motion introduces a directional factor in the lateral traction, and a changing charge pattern or evolving gap can spoil the inversion. The claims concern a precise identifiability obstruction and a conditional prediction method, not arbitrary contacts or observed magnitudes across material pairs.
