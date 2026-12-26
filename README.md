# A fivefold period on a genus-two curve

[Read the illustrated proof (PDF)](period.pdf) · [Typeset source](period.tex) · [Exact arithmetic checks](check.py)

This note answers [user582761's question on Mathematics Stack Exchange](https://math.stackexchange.com/q/5148235) about the curve $C\colon y^2=4x^5+1$. The key is to integrate **both** holomorphic forms over **one** integral cycle. Their two real coordinates determine a pair of integers by elementary inequalities.

Set $\zeta=e^{2\pi i/5}$, $\varphi=(1+\sqrt5)/2$, and $\rho=4^{-1/5}$. Write

$$
B=\int_0^\rho\frac{dt}{\sqrt{1-4t^5}},\qquad
J=\int_1^\infty\frac{dx}{\sqrt{1+4x^5}}.
$$

The exact answer for the positive integral is

$$
\boxed{\frac{5J}{2B}=-4-3\zeta^2-3\zeta^3=3\varphi-4.}
$$

Thus the requested coefficients are $(n_0,n_1,n_2,n_3)=(-4,0,-3,-3)$ and $(a,b)=(-8,6)$ in $5J=B(a+b\varphi)$. **Orientation matters.** The path from infinity to $P=(1,\sqrt5)$ on the positive branch gives $-5J$ and reverses all cycle coefficients.

## 1. A common cycle

Work on the smooth compactification of $C$. Let $\omega_s=x^{s-1}dx/y$ for $s=1,2$, and put

$$
B_s=\int_0^\rho\frac{t^{s-1}\,dt}{\sqrt{1-4t^5}},\qquad
J_s=\int_1^\infty\frac{x^{s-1}\,dx}{\sqrt{1+4x^5}}.
$$

Then $B_1=B$ and $J_1=J$. The function $g=y-\sqrt5(2x^2-2x+1)$ satisfies

$$
g\bigl(y+\sqrt5(2x^2-2x+1)\bigr)=4(x-1)^5.
$$

The other factor is nonzero at $P$. At the unique point at infinity, $x$ and $y$ have pole orders 2 and 5, respectively. Hence the divisor of $g$ is $5P-5\infty$. By [Abel's theorem](https://people.math.harvard.edu/~ctm/math213b/chat/abel-jacobi.pdf), some $\Gamma\in H_1(C,\mathbb Z)$ satisfies

$$
\left(\int_\Gamma\omega_1,\int_\Gamma\omega_2\right)=(5J_1,5J_2).
$$

Here the path defining $J_s$ runs **from $P$ to infinity**. Abel's theorem applies to the full vector, so we cannot choose the two periods independently.

## 2. Which paths generate the periods?

Join $0$ in the $x$-plane to the five finite branch points $b_j=-\rho\zeta^j$. Let $e_j$ run from $Q_-=(0,-1)$ out to $b_j$ on the negative sheet and back to $Q_+=(0,1)$ on the positive sheet. On each radial segment the square root is real.

![The five rays and the corresponding five paths between the two lifts of zero](cycles.svg)

The right-hand diagram records which endpoints are joined. The lifted star is a graph with five edges from $Q_-$ to $Q_+$. The complement of the star on the sphere is an open disk with just one branch point, infinity. Its double cover branched there is again a disk. Thus the lifted graph has one face, whose boundary traverses every edge once in each direction. Attaching that face imposes no relation on the graph's integral cycles. Consequently

$$
H_1(C,\mathbb Z)=\left\lbrace\sum_{j=0}^4 c_j e_j \ \middle|\ c_j\in\mathbb Z,\quad\sum_{j=0}^4c_j=0\right\rbrace.
$$

Substitution of $x=-\zeta^j t$ on each sheet gives

$$
\int_{e_j}\omega_1=2B_1\zeta^j,\qquad
\int_{e_j}\omega_2=-2B_2\zeta^{2j}.
$$

This also corrects the proposed generator. The first period group is exactly

$$
\Lambda_{\omega_1}=2B(1-\zeta)\mathbb Z[\zeta].
$$

Indeed the coefficients sum to zero, and the differences $e_j-e_{j+1}$ give the generators $2B\zeta^j(1-\zeta)$. The ideal $(1-\zeta)$ has index 5 since setting $\zeta=1$ makes the cyclotomic relation $1+\zeta+\cdots+\zeta^4=0$ reduce to $5=0$. In particular $2B$ itself is not a period.

## 3. Two integer constraints

Let $X=5J_1/(2B_1)$ and $D=5J_2/(2B_2)$. For the same coefficients $c_j$,

$$
X=\sum_j c_j\zeta^j,\qquad -D=\sum_j c_j\zeta^{2j}.
$$

The only rational relation on the five powers of $\zeta$ is a multiple of their sum. Together with $\sum c_j=0$ this proves uniqueness. As $X$ is real, conjugation must fix its coefficient vector. Write

$$
(c_0,c_1,c_2,c_3,c_4)=(-2u-2v,u,v,v,u).
$$

Using $\zeta+\zeta^4=\varphi-1$ and $\zeta^2+\zeta^3=-\varphi$ gives

$$
X-D=-5(u+v),\qquad X+D=\sqrt5(u-v).
$$

We need only rough inequalities. Since $0<\rho<1$, we have $B_2<B_1$ and $J_2>J_1$, whence $D>X>0$. Also $\rho>1/\sqrt2$. Bounding each integrand directly gives

$$
B_1>\rho,\quad B_2>\rho^2/2>1/4,\quad J_1<1/3,\quad J_2<1.
$$

For the last two bounds, replace $\sqrt{1+4x^5}$ by $2x^{5/2}$ in the denominator. Thus $D<10$ and $X<5\sqrt2/6<5/4$.

* The only multiple of 5 strictly between $-10$ and $0$ is $-5$. Therefore $u+v=1$.
* Now $5<X+D=5+2X<15/2$. Dividing by $\sqrt5$ leaves 3 as the only possible integer $u-v$.

It follows that $u=2$ and $v=-1$. The class for the positive path is

$$
\boxed{\Gamma=-2e_0+2e_1-e_2-e_3+2e_4.}
$$

For an integral basis take $f_j=e_j-e_{j+1}$ for $0\le j\le3$. The first four partial sums of the coefficient vector give the basis coordinates.

$$
\Gamma=-2f_0-f_2-2f_3,\qquad
\frac{5J}{2B(1-\zeta)}=-2-\zeta^2-2\zeta^3.
$$

Multiplying by $1-\zeta$ and eliminating $\zeta^4$ gives the multiplier stated at the start. For the direction $\infty\to P$ requested in the question the class is $-\Gamma$.

## 4. Integral identities and checks

The same class evaluates both real integrals.

$$
J_1=\left(\frac{3}{\sqrt5}-1\right)B_1,\qquad
J_2=\left(1+\frac{3}{\sqrt5}\right)B_2.
$$

The [beta integral](https://dlmf.nist.gov/5.12) and [reflection formula](https://dlmf.nist.gov/5.5#E3) give

$$
\frac{1}{B_1}\int_0^\infty\frac{dx}{\sqrt{1+4x^5}}
=\frac{\Gamma(3/10)\Gamma(7/10)}{\Gamma(1/2)^2}
=\sqrt5-1.
$$

Consequently $\int_0^1 dx/\sqrt{1+4x^5}=\frac{3+\sqrt5}{2}J_1$.

This also identifies the real oval in the question. Its positive half runs all the way from $-\rho$ to infinity. The negative half returns on the other sheet, so the oval contributes $2(B+(\sqrt5-1)B)=2\sqrt5 B$. The truncated path over $[-\rho,0]$ has distinct endpoints $Q_-$ and $Q_+$.

Run **`python check.py`** with Python 3.9+ and no dependencies. The script checks the polynomial identity, the integer and cyclotomic arithmetic, and independent rational enclosures of all four integrals. The topological argument and the use of Abel's theorem are proved or cited above. The proof does not use a decimal fit.

### Rebuild the illustrations and PDF

The checked-in files can be read directly. To regenerate them, install [ReportLab](https://pypi.org/project/reportlab/) and [Tectonic](https://tectonic-typesetting.github.io/), then run the following in the repository directory.

```sh
python draw.py
tectonic period.tex
```

The drawing script produces `cycles.svg` and the intermediate `cycles.pdf`. The typesetting step produces `period.pdf`.

### Context

The scalar integral was already considered by [pzq_alex and CheeseDangoCat in a separate discussion](https://math.stackexchange.com/q/4862681). The question addressed here is how to identify the integral homology class and justify its coefficients despite the density of the first period group. The proof and illustrations were prepared with OpenAI Codex. This repository is an independent solution note.
