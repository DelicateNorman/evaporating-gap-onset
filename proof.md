# 1. When does a drying array first narrow?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal proposers, including supervision and computing resources.

Tiny errors in the spacing of a wet array can grow while the liquid evaporates. Near the time at which the instantaneous linear growth of the alternating mode changes sign, the liquid-volume history and the nonlinear capillary pressure both matter. We ask whether an extreme fluctuation selected by then drives a macroscopic narrowing.

## Periodic spring-block model

For an integer $m\to\infty$ put
$$
 \delta=1/m,\qquad N=2m^3,\qquad E=m^{-4},\qquad T=1/(2E).
$$
Use periodic indices modulo $N$. The gap widths $h_j$, liquid volumes $V_j$ and forces $F_j$ satisfy
$$
 F_j=\frac{V_j^3}{h_j^6}\dot h_j+\frac{V_j}{h_j^2},\qquad
 F_{j+1}-2F_j+F_{j-1}=4(h_j-1),\qquad \dot V_j=-E h_j .
 \tag{1}
$$
Require mean width one. These are the dimensionless lubrication equations of [1] with spring parameter $K=2$ and periodic boundaries. Use the classical solution while widths and volumes are positive. Start with every $V_j=1$. The mean volume then reaches $1/2$ at $T$ if the solution persists.

## Question

Use the random initial widths on page 2, depending on a fixed $z\in\mathbb R$. Does
$$
 \Pr\{\text{some } h_j\le3/4\text{ by time }T\}
 \longrightarrow 1-\exp(-e^{-z})?
 \tag{2}
$$
Count an event only if it occurs while the solution exists, including the endpoint if regular. No evolution past dry-out or contact is prescribed. The target is a **fixed** width change. We prove the limit for a smaller, vanishing change and hence the upper bound in (2).


\newpage

# 2. Noise scale and partial result

Define $A_*>0$ by the following scalar shooting problem in $s\le0$ (existence and uniqueness on pages 4–5):
$$
 H'=-16sH+8W+16H^3,\qquad W'=H,\qquad
 W(-\infty)=0,\quad
 H(s)\sim A\,\frac{e^{-8s^2}}{\sqrt{-2s}}\quad(s\to-\infty).
 \tag{3}
$$
Use the value $A=A_*$ for which the solution is finite for every $s<0$ and tends to $+\infty$ in $H$ as $s\uparrow0$.

Let $\xi_j$ be independent standard real normals and $\bar\xi$ their sample mean. For all sufficiently large $m$ let
$$
 G=(3\pi)^{-1/4},\quad
 b_m=\sqrt{2\log(2m\sqrt{2/3}/\pi)},\quad u_m=b_m+z/b_m,
$$
$$
 h_j(0)=1+\delta e^{-m^4/2}\frac{A_*}{G u_m}(\xi_j-\bar\xi).
 \tag{4}
$$
Condition on $\max_j|h_j(0)-1|\le1/8$ for definiteness. This conditioning has probability tending to one by a Gaussian union bound. All logarithms are natural.

## Theorem offered for review

For the full system (1), (4), put $B=\log m$. Then
$$
 \Pr\{\text{some } h_j\le1-\delta B\text{ by }T\}
 \longrightarrow 1-\exp(-e^{-z}).
 \tag{5}
$$
The same limit holds for reaching $|h_j-1|\ge\delta B$ somewhere. In particular the upper limit in (2) is at most its proposed value. We also prove that in the exactly alternating subspace the scalar threshold predicts a fixed departure. The missing step concerns the growth from a narrow *localized* excursion to finite amplitude.


\newpage

# 3. Two useful reductions

Let $u=1-Et$, $a_j=h_j-1$, $b_j=u-V_j$, both arrays of mean zero. Write $P$ for projection off constants, $\mathcal D$ for minus the discrete second difference divided by four and $\mathcal A$ for its inverse on mean-zero arrays. Put
$$
 R(a,b)=(u-b)^3/(1+a)^6,\qquad p(a,b)=(u-b)/(1+a)^2 .
$$
Then (1) becomes, with functions applied componentwise,
$$
 P[R(a,b)\dot a+p(a,b)]+\mathcal A a=0,\qquad \dot b=E a.
 \tag{6}
$$
On the positive domain $PR$ acting on mean-zero velocities is positive definite, giving local well-posedness. The original forces are then fixed by (1). Any solution staying in $|a_j|\le1/4$ through times up to $T$ has $|b_j|\le1/8$, so continuation there poses no issue.

## Exact alternating subspace

For $a_j=(-1)^j x$, $b_j=(-1)^j y$ we get $\dot y=Ex$ and
$$
 \dot x=\frac{(2u-1)x+(1+x^2)y+2x^3-x^5}
 {(1-x^2)^2[R(x,y)+R(-x,-y)]/2}.
 \tag{7}
$$
This follows by differencing the two forces; the multiplier of $\mathcal A$ is one at the alternating frequency. For $x(0)>0,y(0)=0$ the right side is positive up to the target.

In the final time interval use $s=\delta^2(t-T)$, so $u=1/2-\delta^2s$. Setting $x=\delta H$, $y=\delta^3 W$ gives (3) at leading order. The force term involving $W$ must be retained, despite the smaller scale of the volume perturbation. For a general array the approximation requires the spatial estimates below.

\newpage

# 4. The incoming solution

Denote by $\phi,\psi$ the linear solution of (3) with $A=1$ (delete the cubic). Explicitly
$$
 \psi=4\sqrt{2/\pi}\int_0^\infty t^{1/2} e^{-8(t-s)^2}\,dt,\qquad
 \phi=\psi'=2\sqrt{2/\pi}\int_0^\infty t^{-1/2} e^{-8(t-s)^2}\,dt.
$$
Differentiate and integrate by parts to check the equations. For $r\to+\infty$, scaling $t$ by $1/(16r)$ and bounding the Gaussian correction by $8t^2$ gives
$$
 \phi(-r)=\frac{e^{-8r^2}}{\sqrt{2r}}(1+O(r^{-2})),\qquad
 \psi(-r)/\phi(-r)=\frac1{16r}(1+O(r^{-2})).
 \tag{8}
$$

## Existence from the remote past

The linear propagator $U(s,t)$ on $t\le s\le0$ has nonnegative entries by cooperativity. In componentwise absolute value, input bounded by $C(\phi,\psi)(t)$ gives output bounded by $C(\phi,\psi)(s)$. Solve
$$
 (H,W)(s)=A(\phi,\psi)(s)
       +\int_{-\infty}^s U(s,t)(16 H(t)^3,0)\,dt .
$$
In the supremum norm with respective weights $\phi,\psi$ this contracts on a ball of radius $2M$ on a sufficiently early tail for $|A|\le M$, because $\int_{-\infty}^s\phi^2\to0$. The relative-to-weight error is $O_M(\int_{-\infty}^s\phi^2)$. Conversely the specified asymptotic and $W(-\infty)=0$ give both initial ratios, so propagation from the remote past gives this integral equation. Use ordinary continuation afterwards. Positive amplitudes give positive solutions increasing in $s$; increasing $A$ increases both components by at least the linear increment. The solution for negative amplitude is obtained by reversing both signs.


\newpage

# 5. A sharp shooting threshold

Small $A>0$ gives a finite solution through zero by the same contraction on the entire interval. Large $A$ forces explosion before zero by $H'\ge16H^3$ starting at $-1$ if reached. Finiteness through zero and explosion strictly before zero are both open in $A$: use continuous dependence and the same blow-up bound from any late large value. Monotonicity thus gives an intermediate value with explosion exactly at zero. At a finite explosion $H$ must diverge since $W'=H$; $W$ stays finite there by integration using $H'\ge16H^3$.

## Comparing near-critical shots

For two nearby positive amplitudes $A_1<A_2$ about such a value, both solutions exist up to $-1$ and have uniformly bounded $W$ until their first explosion or zero. Put $Z_i=H_i^{-2}$ on this last interval. Then
$$
 Z_i'=32s Z_i-16 W_i Z_i^{3/2}-32 .
$$
At $-1$, $Z_1-Z_2\ge c(A_2-A_1)$ by page 4. Since $W_2\ge W_1$ and the $Z_i$ are bounded there and later,
$$
 (Z_1-Z_2)'\ge-C(Z_1-Z_2).
$$
Hence the difference stays at least $c'(A_2-A_1)$ up to the first endpoint. This gives uniqueness of $A_*$ by comparison with a nearby shot and monotonicity.

For a deficit $\tau>0$ below $A_*$ this gives $H(0)\le C/\sqrt\tau$. For an excess $\tau$ above, the earlier explosion leaves $Z_*$ at least $c'\tau$ there. Since $Z_*'$ is bounded on $[-1,0)$, the earlier explosion precedes zero by at least $c''\tau$. We will use
$$
 \tau=B^{-3/2},\qquad B=\log m .
$$
Thus a subcritical shot is $o(B)$ and a supercritical one can reach any fixed multiple of $B$ with time to spare.


\newpage

# 6. Linear transfer before the final window

Use an orthonormal discrete Fourier basis with angle $\pi+\theta$ taken modulo $2\pi$, $-\pi\le\theta<\pi$. Omit the constant mode. With $\alpha=\sec^2(\theta/2)$, linearizing (6) on a mode gives transfer factors
$$
 \dot f=\frac{2u-\alpha}{u^3} f+g/u^3,\qquad
 \dot g=E f,\qquad (f,g)(0)=(1,0).
 \tag{9}
$$
This positive system is decreasing in $\alpha$ in componentwise order. Stop at $s=-B$, denoting that time by $t_0$, with $u_0=1/2+\delta^2 B$. For $|\theta|\le\delta^2 B$ we claim
$$
 f(t_0)=\exp\left(\frac1E\int_{u_0}^1\frac{2v-\alpha}{v^3}\,dv\right)
 \sqrt{\frac{2-\alpha}{2u_0-\alpha}}\,[1+O(B^{-2})],
 \quad
 \frac{g(t_0)}{f(t_0)}=\frac{Eu_0^3}{2u_0-\alpha}[1+O(B^{-2})].
 \tag{10}
$$

## Proof

For $d=2u-\alpha$ put $r=g/f$, $R=Eu^3/d$. Then
$$
 \dot r=E-(d/u^3)r-r^2/u^3,\qquad
 (r-R)^{\cdot}=-(d+r+R)(r-R)/u^3-R^2/u^3-\dot R .
$$
Here $|\dot R|+R^2\le C E^2/d^2$. Since $d$ decreases, variation of constants bounds $|r-R|$ by $CE\exp(-\int_0^t d\,dt')+CE^2/d^3$. The first term has time integral $O(E)$ because $d$ stays bounded below on the first half of the interval. The second integrates to $O(E/d(t_0)^2)=O(B^{-2})$. Insert $r$ into $\dot f/f$ and integrate $R/u^3$ exactly to obtain (10).

\newpage

# 7. The incoming Gaussian field

Write $\theta_k=2\pi k/N$ for $-N/2\le k<N/2$, and $\Delta=\delta^2$, $L=N\Delta=2m$. Modulate the original **unconditioned** noise by $(-1)^j$ and take its unitary discrete Fourier transform $\widehat\xi_k$. Define on the continuous circle of length $L$
$$
 U_m(y)=\frac1{G\delta\sqrt N}
 \sum_{|\theta_k|\le\Delta B}
 e^{-3(\theta_k/\Delta)^2/8}\widehat\xi_k
 e^{\mathrm i\theta_k y/\Delta} .
 \tag{11}
$$
The removed sample mean is outside this band. We will use the field at $y_j=j\Delta$.

In (10), direct expansion of the exponent gives
$$
 \frac{m^4}2-8B^2-\frac38(\theta/\Delta)^2+O(\delta^2 B^4)
$$
uniformly in the band: the integral at $u_0=1/2$ is $2-3\alpha/2$. The square root is $(\delta\sqrt{2B})^{-1}(1+O(\delta^2 B))$. For all omitted nonconstant modes use monotonicity in $\alpha$ and the transfer at $|\theta|=\Delta B$ to get an extra factor $\exp(-3B^2/8+o(1))$ relative to the maximum, enough to beat every power of $m$.

## Data at $s=-B$

Let $a^L,b^L$ be the linearized evolution from (4). With probability tending to one, uniformly in $j$,
$$
 \left(\frac{(-1)^j a^L_j(t_0)}{\delta\phi(-B)},
 \frac{(-1)^j b^L_j(t_0)}{\delta^3\psi(-B)}\right)
 =\frac{A_* U_m(y_j)}{u_m}(1,1)+O(B^{-2}).
 \tag{12}
$$
Indeed (8) and (10) give the coefficients in (11) with relative errors $O(B^{-2})$. The variance sum in (11) is bounded by Gaussian summation, so the errors after division by $u_m$ have standard deviations $O(B^{-2}/u_m)$. Use a Gaussian union bound over $2m^3$ sites.


\newpage

# 8. Why the length is $2m$

With Fourier transform $\int k(y)e^{-\mathrm i\omega y}\,dy$, take the real Gaussian kernel $\widehat k=G^{-1}e^{-3\omega^2/8}$. Indeed
$$
 \frac{1}{2\pi}\int_{\mathbb R}e^{-3\omega^2/4}\,d\omega
 =\frac1{\sqrt{3\pi}}=G^2 .
$$
Thus convolving real white noise on the line with $k$ gives a centered unit-variance Gaussian process $U$ of covariance $e^{-y^2/3}$. On the circle of length $L$, use the periodized kernel. The resulting Fourier series has the same law as (11) in its retained modes: the coefficients of real white noise in a normalized Fourier basis have the same independent Gaussian coordinates subject to conjugacy. The removed frequencies have sup norm smaller than any power of $\delta$ with high probability, by bounding the expected absolute coefficient sum. This holds also for every fixed derivative order.

## Couplings and regularity

The sup norms of each fixed finite list of derivatives of $U_m$ are $O(\sqrt B)$ with high probability. For example use a mesh of width at most $m^{-3}$, bounded variance at every mesh point and the union bound. Between points use Cauchy–Schwarz and the global $L^2$ norm of the next derivative, whose expected square is $O(L)$. The same reasoning applies to $U$ on intervals of length $L$ and to the circle convolution. For these smooth kernels one may take smooth versions by differentiating in mean square and using local Sobolev embedding.

Cutting off $k$ smoothly outside radius $B$, leaving it unchanged up to $B/2$, changes the processes by $o(1/b_m)$ uniformly with high probability: the expected squared $H^1$ errors are $O(L e^{-c B^2})$. The cutoff can use a fixed smooth bump rescaled by $B$. On intervals separated by gaps greater than $2B$ this gives independent copies of the same restricted process on the line and circle.


\newpage

# 9. Both signs of the extreme

We claim
$$
 \Pr\{\max_j |U_m(y_j)|\le b_m+z/b_m\}
 \longrightarrow \exp(-e^{-z}).
 \tag{13}
$$
The grid and continuous maxima differ by $o(1/b_m)$ by page 8. For the line process over length $L$ at level $v=b_m+z/b_m$, the expected upcrossing count is
$$
 L\,\frac{\sqrt{2/3}}{2\pi}e^{-v^2/2}\longrightarrow e^{-z}/2 .
$$
The Poisson upcrossing theorem [3, Theorem 2.21] applies since the covariance has second derivative $-2/3$ at zero and decays faster than the Berman condition requires. The chance of starting above level is negligible. Thus the probability of no positive exceedance tends to $\exp(-e^{-z}/2)$. This argument also works with a deterministic $o(1/b_m)$ level shift.

## Passage to two signs

Use equal blocks of length $B^3$ separated by gaps $3B$, leaving a gap at the seam. Drop the gaps and leftover piece: their total length is $o(L)$ and the number of intervals is $O(L/B^3)$. The expected upcrossing bound and starting-value tails make the error $o(1)$ for either sign. This holds on the circle as well: by Gaussian periodization the variance and derivative variance differ from the line values by $O(e^{-cL^2})$.

Use page 8's cutoff for the remaining blocks. The chance that any block sees both signs of exceedance tends to zero. Indeed discretize within blocks at spacing at most $B^{-2}$ with $O(B^5)$ points each. The derivative estimate costs $o(1/b_m)$ in level. The difference at any pair is Gaussian of variance at most $2+O(e^{-cB^2})$ by nonnegative original covariance. A union bound costs $O(L B^{10})e^{-v^2+o(1)}=o(1)$.

For $n$ independent retained blocks the one-sign block probability $p$ thus satisfies $np\to e^{-z}/2$ by the line result. The absolute exceedance probability per block is $2p-o(1/n)$ by the pair bound and independence. This gives (13) after undoing the cutoff by level squeezes.


\newpage

# 10. Stability estimate for the actual array

Here all spatial 2-norms are unnormalized. Write $(a_0,b_0)$ for a smooth mean-zero comparison path, with $\dot b_0=Ea_0$ and residual $r$ in the first equation (6). In this section the subscript 0 denotes a path, not a site. Let $e=a-a_0$, $d=b-b_0$, $\lambda=(2u-1)/u^3\ge0$, and $S$ be shift by one site. Define
$$
 Y^2=\sum_j 2\int_0^{e_j} t R(a_{0j}+t,b_j)/u^3\,dt.
$$
In the range where the four arrays are small in sup norm, $Y$ and $\|e\|_2$ are uniformly equivalent. We claim
$$
 \dot Y\le(\lambda+C M)Y+C(\|d\|_2+\|r\|_2), \tag{14}
$$
where, writing $|f|_\infty$ for the array maximum,
$$
\begin{aligned}
 M={}&E+|\dot a_0|_\infty+|b|_\infty+
 \lambda(|a_0|_\infty+|e|_\infty) \\
 &+|a_0|_\infty^2+|e|_\infty^2+|(1+S)a_0|_\infty .
\end{aligned}
$$

## The pressure and mobility errors

Differentiating $Y^2/2$ gives $\langle e,R(a,b)\dot e\rangle/u^3$ plus $O(E+|\dot a_0|_\infty)Y^2$ in absolute error. Here $\dot b=Ea$ and $\dot u=-E$; no bound for $\dot a$ is needed. The coefficient difference on $\dot a_0$ costs $C|\dot a_0|_\infty(\|e\|_2^2+\|e\|_2\|d\|_2)$. We use (14) only with $|\dot a_0|_\infty\le1$.

For the pressure difference first vary $b$ at fixed $a_0$, costing $C|d_j|$ per site. Then expand in $a$ at $b$ fixed:
$$
 p(a,b)-p(a_0,b)=-2ue+3u(2a_0e+e^2)
  +O((|b|_\infty+|a_0|_\infty^2+|e|_\infty^2)|e|).
$$


\newpage

# 11. Keeping the alternating cancellation

On the mean-zero subspace, $\mathcal A-I\ge (1+S)^*(1+S)/4$ by the symbols on page 6. Moreover,
$$
\begin{aligned}
 \left|\sum e_j^3\right|&\le C |e|_\infty\|e\|_2\|(1+S)e\|_2,\\
 \left|\sum a_{0j}e_j^2\right|&\le C |(1+S)a_0|_\infty\|e\|_2^2
    +C |a_0|_\infty\|e\|_2\|(1+S)e\|_2 .
\end{aligned}
$$
Average each sum with its shift. For the first factor the sum of two cubes, and for the second use $e_j^2-e_{j+1}^2=(e_j-e_{j+1})(e_j+e_{j+1})$. Absorb the terms containing $\|(1+S)e\|_2$ by the negative quadratic form from $\mathcal A-I$ and Young's inequality. The remaining linear growth is $\lambda\|e\|_2^2$, which can be replaced by $\lambda Y^2$ at cost $C\lambda(|a_0|_\infty+|e|_\infty+|b|_\infty)Y^2$. This proves (14), using an upper derivative at $Y=0$ or regularizing the square root.

## The volume integral

Set
$$
 L(t)=\exp\left(-\int_t^T\lambda(v)\,dv\right),\qquad
 k(t)=\int_0^t L(v)/L(t)\,dv .
$$
Since $\lambda(t)\ge 2E(T-t)$,
$$
 k(t)\le C\frac{\delta^{-2}}{1+|s|},\qquad
 L(t)\le e^{-s^2},\qquad L(t_0)=e^{-8B^2+o(1)} .
$$
Indeed in lag $v$ the damping is at least $2E(T-t)v+Ev^2$. The last evaluation uses page 7 at $\alpha=1$. Earlier $L$ was the spatial length; from here on $L(t)$ denotes this time weight.

\newpage

# 12. Entry into the final window

Starting at any $t_1$, write $Z(t)=\sup_{t_1\le v\le t}Y(v)/L(v)$. In (14) one may use
$$
 \frac{\|d(t)\|_2}{L(t)}
 \le \frac{\|d(t_1)\|_2}{L(t_1)}+CE k(t)Z(t).
$$
Thus by Gronwall,
$$
 Z(t)\le
 \left[\frac{Y(t_1)+C(t-t_1)\|d(t_1)\|_2}{L(t_1)}
  +C\int_{t_1}^t\frac{\|r(v)\|_2}{L(v)}\,dv\right]
 \exp\left(C\int_{t_1}^t(M+E k)\,dv\right).
 \tag{15}
$$
The integral of $E k$ is $O(\log m)$ on $[0,T]$ and $O(\log B)$ on $[t_0,T]$ by page 11.

## Early errors are negligible

Use the high probability event $\max|\xi_j|\le m$. The linear solution in (12) and its time derivatives through order one have 2-norm bounded by $m^C L(t)$ on $[0,t_0]$. Indeed $L(0)=\exp(-m^4/2)$, the largest transfer is at $\alpha=1$, and the proof of (10) works at every earlier time. The maximal symbol of $\mathcal A$ is $O(N^2)$, still polynomial.

Use this linear path for comparison in (15). Its nonlinear residual has norm at most $m^C L^2$ by Taylor expansion of (6). Until $Y\le L$ ceases to hold, the error and volume error are bounded by a polynomial times $L$, so $\int M=O(1)$ since $L(t_0)$ beats every power. Thus $Z(t_0)\le m^C L(t_0)$, with the same bound up to any earlier stop. This closes the bootstrap from zero error. In particular at entry the two actual arrays differ from their linear versions by at most $m^C L(t_0)^2$ in 2-norm.


\newpage

# 13. The spatial family of comparison shots

In (12) retain just the band of (11) in $a^L,b^L$. Interpolate these two arrays after modulation, using the same continuous Fourier convention as in (11). Divide them by $\delta,\delta^3$, respectively, to define initial functions $H(-B,y),W(-B,y)$. Here $y$ is the spatial coordinate. Solve the differential equations of (3) at each $y$, to the earlier of zero and the first time
$$
 \mathcal H(s):=\max_y |H(s,y)|=2B.
$$
All functions are periodic in $y$ with period $2m$.

By the coefficient comparison in (12) and the mesh argument on page 8, with probability tending to one
$$
 \left(\frac{H(-B,y)}{\phi(-B)},\frac{W(-B,y)}{\psi(-B)}\right)
 =A(y)(1,1)+O(B^{-2}),\qquad A(y)=A_* U_m(y)/u_m .
 \tag{16}
$$
The same error bound holds for each fixed finite list of spatial derivatives, since frequency powers preserve Gaussian summability. The derivatives of $A(y)$ in this list are bounded by constants on an event of probability tending to one. We can impose $\sup |A|\le A_*+\nu$ for any fixed small $\nu>0$ by (13) and interpolation.

## Uniform integral control

Choose $\nu$ small enough so the shot from the remote past at $A_*+2\nu$ exists through $s=-1$. Its positive components then bound the absolute values through $-1$ by (16), positivity and comparison, and are bounded by $C(\phi,\psi)$ there. On $[-1,0]$ up to the stop, $\sup_y |W|\le C+2B$. Consequently whenever $\mathcal H\ge B^{1/2}$ its derivative almost everywhere is at least $8\mathcal H^3$ for large $m$. For a useful integral bound the threshold here needs to be made independent of $B$; we do this next.


\newpage

# 14. Derivatives up to the stop

In fact $|W(s,y)|\le C+\max_{-1\le v\le s}\mathcal H(v)$ after $-1$. At a first hit of a sufficiently large **constant** $K$ by $\mathcal H$, take a maximizing point. At that point the signed growth is at least $8K^3$. The increasing branch persists: while the current norm is at least half the running maximum and above $K/2$, any maximizing point has outward derivative at least $8\mathcal H^3$. The maximum is locally Lipschitz, so this prevents any decrease there. Thus
$$
 \int_{-B}^{s_{\rm stop}}\mathcal H^2\,ds\le C\log B
 \tag{17}
$$
by integration of $d\log\mathcal H/ds$ once the constant has been reached.

## Smooth dependence on space

Below, $B^C$ may have different fixed exponents at different occurrences. Up to the stop, for any fixed finite list of derivative orders,
$$
 |\partial_y^k H|+|\partial_y^k W|\le B^C e^{-8s^2}.
 \tag{18}
$$
Indeed for $k=0$ use page 13. For higher orders differentiate (3) and propagate by the linear system on page 4. In its two weighted norms the diagonal term $48H^2\partial_y^kH$ costs a factor at most $\exp(48\int\mathcal H^2)$ by Gronwall. Products of three lower derivatives cost at most a power of $B$ in the forcing divided by $\phi$, by induction and (8). Equation (16) bounds the initial norms, proving (18). The same bounds for one additional time derivative in $s$ follow from (3).

Put $D=e^{-8s^2}$. Throughout this window $D/L(t)=1+o(1)$ uniformly, by Taylor expansion as on page 7. Spatial derivatives of fixed order thus remain bounded by a power of $\log m$ times this same time weight. We will use orders up to six.

\newpage

# 15. Correcting the slowly varying pressure

Start with the raw arrays
$$
 a^r_j=(-1)^j\delta H(s,y_j),\qquad
 b^r_j=(-1)^j\delta^3 W(s,y_j).
$$
At continuous $y$ and sign $\sigma=\pm1$, write the local force including an identity in place of $\mathcal A$:
$$
 J_\sigma=
 R(\sigma\delta H,\sigma\delta^3W)\sigma\delta^3 H'
 +p(\sigma\delta H,\sigma\delta^3W)+\sigma\delta H .
$$
Define $J_{\rm e}=(J_++J_-)/2-u$ and $J_{\rm o}=(J_+-J_-)/2$. By Taylor expansion, with an absolute exponent $C$,
$$
 |J_{\rm e}|\le B^C\delta^2 D,\qquad
 |J_{\rm o}|\le B^C\delta^5 D.
$$
Indeed the odd part has order-three coefficient
$$
 H'/8+2sH-W-2H^3=0
$$
by (3). The even part contains the much larger quadratic pressure term. Its bound also holds after two spatial derivatives or an additional $s$ derivative, by (18) and the equations for higher time derivatives.

## A comparison path with the correct volume history

Sample $J_{\rm e}$ at $y_j$ and set
$$
 a_0=P a^r-\mathcal D J_{\rm e},\qquad
 b_0=P b^r-E\int_{t_0}^t\mathcal D J_{\rm e}(v)\,dv .
 \tag{19}
$$
Then $\dot b_0=E a_0$. The width correction has sup norm at most $\delta^6 B^C D$ since the second difference costs $\Delta^2=\delta^4$. Its time derivative costs an additional $\delta^2$, and the volume correction is at most $\delta^8 B^C D$ by the window length and increasing weight. Yet applying $\mathcal A$ to the width correction produces **exactly** $-P J_{\rm e}$, as required for (6).


\newpage

# 16. Residual of the comparison path

On alternating samples, $I-\mathcal D$ acts as a signed second difference on the smooth amplitude. Hence for $1\le k\le3$,
$$
 |(I-\mathcal D)^k a^r|_\infty
 \le \delta^{1+4k} B^C D
$$
by (18). The same bound with two more powers of $\delta$ holds for $b^r,\dot a^r$. Taking the mean eliminates all terms involving $\mathcal D$ and bounds the error of projecting by the $k=3$ estimate.

On the band with $\mathcal D$ eigenvalues at least $1/2$, $\mathcal A-I$ is bounded in modulus by twice $I-\mathcal D$. On the remaining nonconstant frequencies use $\|\mathcal A\|\le C N^2$ and the $k=3$ estimate, since there $I-\mathcal D$ has eigenvalues above $1/2$. Thus
$$
 \|(\mathcal A-I)P a^r\|_2
 \le\sqrt N B^C D(\delta^5+N^2\delta^{13})
 \le\sqrt N B^C D\delta^5 .
$$
Constants have been absorbed in $B^C$. Combining with page 15 and the smooth local force gives
$$
 \|r(t)\|_2\le\sqrt N\,\delta^5 B^C L(t)
 \tag{20}
$$
for the residual of (19). This calculation is sensitive to the initial perturbation being concentrated near the alternating frequency by the time of entry.

## Initial errors

The negligible omitted modes on page 7, the early comparison on page 12 and the endpoint correction in (19) give
$$
 \frac{Y(t_0)+\delta^{-2}B\|d(t_0)\|_2}{L(t_0)}
 \le\sqrt N\,\delta^6 B^C .
$$
Here the initial volume correction in (19) vanishes. It is essential to initialize both components from the actual linear transfer, not from a leading-order asymptotic with a relative error of order $B^{-2}$.


\newpage

# 17. Tracking and the probability law

Use (15) from $t_0$ with bootstrap $Z\le\delta^{5/4}$. Then $|e|_\infty\le C\delta^{5/4}$ and $|d|_\infty\le \delta^{13/4}B^C$ by the volume estimate. Equations (17)–(19) give
$$
 \int_{t_0}^{t_{\rm stop}} |a_0|_\infty^2\,dt=O(\log B),\qquad
 |(1+S)a_0|_\infty+|\dot a_0|_\infty+|b_0|_\infty\le\delta^3 B^C .
$$
The first difference costs $\Delta$ on the amplitude. Also $\lambda=O(\delta^2 B)$ throughout. Thus every other term in $\int M$ in (14) is $o(1)$. Using (20) and the initial errors gives
$$
 Z\le\sqrt N\,\delta^3 B^C\le\delta^{3/2} B^{C'}.
$$
This closes the bootstrap and ensures continuation. Uniformly up to the stop,
$$
 a_j(t)=(-1)^j\delta H(s,y_j)+o(\delta).
 \tag{21}
$$

## From the common random seed to a narrowing

Recall $\tau=B^{-3/2}$. If $\sup|A(y)|\le A_*-2\tau$, the absolute data in (16) are bounded by the shot with amplitude $A_*-\tau$ at $-B$. Thus all amplitudes stay $o(B)$ by page 5, and neither target in (5) is reached. If $\sup|A(y)|\ge A_*+2\tau$, at a maximizing point after a common sign change the data dominate the positive shot at $A_*+\tau$. This uses the exponentially small tail error on page 4. Therefore a stop at $2B$ occurs by zero.

At that stop one of the nearest sites of either parity gives the negative sign in (21), with only $O(\Delta B^C)=o(1)$ loss in $H$ by (18). Thus there is a narrowing of at least $\delta B$. The two seed cutoffs correspond to levels $u_m\pm O(u_m\tau)=u_m+o(1/b_m)$ in (13), proving (5).

\newpage

# 18. What the pure alternating pattern predicts

For comparison choose exactly alternating data in (7),
$$
 x(0)=A\delta^2 e^{-m^4/2},\qquad y(0)=0 ,
$$
with a fixed $A>0$. The two sites repeat, and a positive $x$ means that every other gap narrows. The linear transfer (10) now gives ratios tending to $A$ in (16) without a spatial envelope, since $\alpha=1$. The same early estimate applies: in page 12 only an initial polynomial times $L(0)$ was used. The comparison of pages 13–17 also applies with constant spatial amplitude for $A$ sufficiently close to $A_*$. For general fixed $A$ the following direct argument avoids assuming existence to $s=-1$.

## Direct comparison

At $s=-B$ the ratios to $\delta\phi,\delta^3\psi$ tend to $A$. While $0\le H=x/\delta\le 2B$, $W=y/\delta^3$ stays $O(B^2)$ by $W'=H$. Equation (7) has the scaled form
$$
 H'=(1+\theta)(-16sH+8W+16H^3),\qquad
 |\theta|\le C\delta^2 B^C .
$$
Indeed the numerator terms have the indicated signs with relative corrections $O(\delta^2 B^2)$, and the averaged resistance is even under joint sign reversal. All quantities on the right are nonnegative through zero. For bounded comparison amplitudes on any fixed early tail ending at $-S<0$, this multiplicative error has negligible effect on their relative sizes: details follow on the next page.


\newpage

# 19. Finite departure and the unresolved step

Compare the scaled pair of page 18 with its shot (3) on $[-B,-S]$, choosing $S$ so large that the incoming shot is bounded by $2A(\phi,\psi)$ there. Use the same weighted norm and propagation as on page 4. Until the scaled pair exceeds $3A$ in that norm, the normalized forcing from $\theta$ is at most $\delta^2 B^C$ by (8), and the cubic difference costs $C_A\phi^2$ times the normalized error. Gronwall gives $o(1)$ error and closes this bound. Ordinary continuous dependence now gives convergence on every compact time interval before explosion, including through zero for $A<A_*$.

Thus for $A<A_*$ no quarter-width departure occurs by $T$. For $A>A_*$ the limiting shot explodes strictly before zero. It reaches arbitrarily large fixed values with a fixed positive margin in time. In (7) all the way up to $x=1/4$ we have $u\ge1/2$ and $0\le y\le1/8$, so $\dot x\ge c x^3$ with an absolute $c>0$. Starting at $H=M$ the remaining scaled time required is at most $1/(2cM^2)$. This proves the quarter-width event for all sufficiently large $m$ by taking $M$ large first.

## Why not apply this to the random maximum?

In the actual random array the pressure at a localized peak is not set by (7). The inverse discrete Laplacian in (6) sees other gaps. Estimate (21) is uniform through a slowly growing scaled amplitude, but it is not a relative estimate on the subsequent motion when some gaps deviate by order one. The energy argument depends on small coefficient variations and allows logarithmic losses from (17). It gives no comparison principle forcing continued growth up to $1/4$.

To prove (2) it would suffice to show that the chance of crossing the smaller threshold but missing the larger one tends to zero. Conversely a positive lower bound for that missed fraction along a subsequence would refute (2).


\newpage

# 20. Certifying the entrance amplitude

The supplied verifier gives
$$
 0.27412280436<A_*<0.27412280438 .
$$

## Starting at $s=-2$

By (8)'s integral proof, $\phi(-r)\le e^{-8r^2}/\sqrt{2r}$ for $r\ge2$. Thus $\int_{-\infty}^{-2}\phi^2\le e^{-64}/256$. On the unit ball in the two weighted norms of page 4 the integral map is a contraction for $0<A<1/2$ there. Both ratios at $-2$ differ from $A$ by at most $16 e^{-64}/256<10^{-26}$.

For the linear values use the Taylor series of $\psi$ at zero with
$$
 c_0=2\sqrt{2/\pi}\,8^{-3/4}\Gamma(3/4),\quad
 c_1=\sqrt{2/\pi}\,8^{-1/4}\Gamma(1/4),\quad
 c_{j+2}=\frac{8-16j}{(j+1)(j+2)}c_j.
$$
Use terms through 379 and differentiate for $\phi$. At $-2$, consecutive terms of either parity from order 380 on have absolute ratio less than $1/2$, including in the derivative. Double the first omitted term bounds for both parities.


## Validated continuation

At each step take $M\ge1$ strictly above the two absolute values. In complex time on the disk of radius $R=1/(100+128M^2)$ the two components stay within $2M$. Indeed until this bound the right sides have modulus at most $(81+128M^2)M$ since $|s|\le2+R$ on that disk. Integrate radially and use analytic continuation. For a step at most $R/4$, Cauchy estimates bound each remainder after degree 60 by $M/4^{60}$. We use dyadic times, exact polynomial recursions with 320-bit balls, and include these truncation bounds.

\newpage

# 21. Checks and sources

For the lower trial **verify.py** reaches zero in 3683 steps with $H(0)$ between 226800 and 226820. For the upper trial it stops after 2497 steps when $s+1/(32H^2)<0$, sufficient by (3). **negative.py** rejects nine bad cases. **audit.py** independently uses integral starting values, removes the exponential and switches to $r=1/H$ to avoid overflow:
$$
 \frac{ds}{dr}=\frac{-r}{16-16sr^2+8Wr^3},\qquad
 \frac{dW}{dr}=\frac{-1}{16-16sr^2+8Wr^3}.
$$
It estimates $A_*$ as $0.27412280436054$ and compares (9) with the limiting linear gain at twelve size/frequency combinations. These are numerical checks only. In (4) use the exact shooting definition: no fixed rounding error is negligible for arbitrarily large $m$.

## Sources

1. A. Hadjittofis, J. R. Lister, K. Singh and D. Vella, [Evaporation effects in elastocapillary aggregation](https://doi.org/10.1017/jfm.2016.80), [preprint](https://arxiv.org/abs/1506.07241v2), equations (2.1), (2.3), (2.5) and Section 4. Our $V_j=x_j h_j$ in their notation. Their numerical boundary convention, fixed noise and near-contact adjustments differ from (1)–(4).
2. K. Singh, J. R. Lister and D. Vella, [A fluid-mechanical model of elastocapillary coalescence](https://doi.org/10.1017/jfm.2014.102), [preprint](https://arxiv.org/abs/1310.4530v2), (2.15), (3.1) and Section 4. The alternation is already present in the non-evaporating linear instability. The general evaporation question from their discussion is addressed in [1].
3. M. F. Kratz, [Level crossings and other level functionals of stationary Gaussian processes](https://arxiv.org/abs/math/0612577v1), Lemma 2.1 and Theorem 2.21 (Leadbetter et al.).

The fixed-departure question (2) is newly posed here. We did not find it stated or resolved in these works.
