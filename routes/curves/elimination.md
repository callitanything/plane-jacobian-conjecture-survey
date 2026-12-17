# A matrix calculation for an entire family of rulings

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

[The ruled surface argument](ruling.md#the-extra-conditions-for-a-ruling) leaves a polynomial Jacobian equation. A calculation in just one weighted degree excludes the last **numerical family** in one case. Its size is independent of the large pole order.

The method has a classical counterpart. For an ordinary homogeneous ideal with a finite projective zero set, [Batselier, Dreesen and De Moor, Theorem 4.1 and §4.2](#macaulaynull) relate the nullity of a Macaulay matrix in sufficiently high degree to multiplicities. They use differential functionals at roots. Here we exhibit a value and a derivative, prove directly that they span the kernel in weight twelve and intersect that kernel with a monomial image. This avoids needing either a regularity bound or an assumption on the dimension of the zero set.

## The geometric scope

**[Q0069](../../cases/Q0069.md), Theorem 320.** Work over $\mathbb C$. Suppose $J(z,q)$ is a nonzero constant, $\mathbb C(z,q)\subsetneq\mathbb C(x,y)$ and $\deg z/\deg q=D/2$ in lowest terms, $D\ge3$. At least one of these three conditions fails.

1. On the smooth projective model of $\mathbb C(x,y)$ over $\mathbb C(q)$, every pole of $z$ has order $D$.
2. On the model over $\mathbb C(z)$, every pole of $q$ has order two.
3. Put $q=\varepsilon^{-2}$, $v_\ast=\varepsilon^Dz$. Normalize $\mathbb P^1_{v_\ast}\times\mathbb A^1_\varepsilon$ in $\mathbb C(x,y)(\varepsilon)$. Its fiber at zero is smooth.

This is a conditional exclusion in the **full source field**. The fiber here is a special fiber of a normalization after a base change. Smoothness of ordinary fibers of $q$ gives no such premise in this calculation.

The table lists the earlier reductions used in the last exclusion. Write $E$ for the section, $A=E^2$, $G(t,s)=0$ for the ramification curve on the affine chart, $k=\deg_s G$, and $m$ for its local intersection multiplicity at the point of $E$ on the omitted fiber. Set $d=k-m$.

| Input | What it supplies under the three conditions |
| --- | --- |
| [Q0057](../../cases/Q0057.md), [Theorem 257](ruling.md#the-extra-conditions-for-a-ruling) and Corollary 260 | [The surface and the Jacobian equation](ruling.md#which-equations-still-have-to-hold) with $r=A-2$ and $rk=D+1$. |
| [Q0062, Corollary 284](lower.md#why-the-two-small-graph-degrees-are-separate) and [Q0063, Theorem 290](changing.md#a-divisibility-test-using-two-determinants) | $d>0$, $T=Ad+1$ divides $m$. Put $\ell=m/T$. |
| [Q0064](../../cases/Q0064.md), Theorem 296 through [Q0067](../../cases/Q0067.md), Theorem 314 | Either $(A,\ell,k,D)=(3,2,7d+2,7d+1)$ with $d$ even or $(4,1,5d+1,10d+1)$. |
| [Q0068](../../cases/Q0068.md), Theorem 315 | Two recurrences exclude the first of these families. |
| [Q0066](../../cases/Q0066.md), Lemma 308 with the bounds below | Two differential equations for the second family. |

The rest of this chapter can be checked independently starting with (934)–(935) and the squarefreeness and degree of $a$. The matrix computation checks none of the preceding geometric reductions.

## Four coefficients of the Jacobian

In the remaining family write

$$
\begin{aligned}
r&=2,\quad A=4,\quad T=4d+1,\quad d\ge1,\\
L&=k=5d+1,\quad D=2L-1,\quad
u=d/T=(L-1)/(4L+1).
\end{aligned}
\qquad\text{(933)}
$$

Translate $s$ by an affine function of $t$ to give the roots of $G$ sum zero. In these coordinates

$$
\begin{aligned}
q&=a(t)s^2+p(t)s+q_0(t),\quad z=b(t)s^D+\cdots,\\
J_{t,s}(q,z)&=c G^2,\qquad D a'b-2ab'=c\ne0,\\
G^2&=s^{2L}+\rho_2s^{2L-2}+\rho_3s^{2L-3}+\cdots .
\end{aligned}
$$

The polynomial $a$ is monic of degree eight and is squarefree by the leading equation. The translation introduces a linear term in the chart transition, giving $\deg p=9$. Regularity on the other chart gives $\deg(p^2-4aq_0)\le8$. By the second coefficient equation $p=LH a'-H'a$, with $H$ quadratic. Scaling $s$ and translating $t$ give $H=t^2-h_0$.

Expand $Y=\sqrt a\sim t^4$ at infinity. Write $\mathcal D=H\thinspace d/dt$, $v=p/(2a)=L\mathcal D Y/Y-t$. Use $[\thinspace] _ +$ for the polynomial part and $[\thinspace] _ -$ for the rest. Then

$$
\begin{aligned}
\rho_2&=-Lu[v^2]_+,\\
\rho_3&=\frac{2L}{3}u(1-u)[v^3]_+
+2Lu^2[v[v^2]_-]_+ .
\end{aligned}
\qquad\text{(934)}
$$

Indeed the two groups of roots of $G$ from [Q0063](../../cases/Q0063.md) consist of $d$ roots $-v+O(t^{-4})$ and $T$ roots of mean $uv+O(t^{-4})$ with deviations $\delta_i=o(1)$. The sum of squares of the roots, counting each root twice, equals $-2\rho_2$. Hence $\sum\delta_i^2=-Lu[v^2]_-+O(t^{-3})$. For the cubes the negative powers of $v^2$ now contribute through $6uv\sum\delta_i^2$. The sum of the cubes equals $-3\rho_3$ and $\sum\delta_i^3=o(1)$, proving the second formula.

The coefficient comparison in [Q0066](../../cases/Q0066.md) supplies two more relations for the argument in [Q0069](../../cases/Q0069.md). There are polynomials $\Xi,G_4$ of degrees at most three and four with

$$
\begin{aligned}
H^2Y''+\Xi Y'-\nu Y&=O(t^{-4}),\\
-8\mathcal D^3Y+(E_4-G_4')Y+2(L-1)G_4Y'&=O(t^{-4}),\\
\nu&=\Xi'/D-2t^2/L-2\rho_2/(DL^2).
\end{aligned}
\qquad\text{(935)}
$$

The coefficient $E_4$ is

$$
\begin{aligned}
E_4={}&\frac{8(L+1)(2L+1)}{L^2(L-1)}t^3
-\left(\frac{24}{L^2}+\frac{24/L^2+16}{L-1}\right)h_0t\\
&+\frac{12}{L^3(L-1)}
\bigl(\rho_3-L\mathcal D\rho_2-2t\rho_2\bigr).
\end{aligned}
$$

The bounds for using these equations at $A=4$ matter. The earlier contradiction for large $A$ is unnecessary. Here $2L\ge12=A^2-4$. In the third coefficient equation the exceptional degree $(D+2)A\ge52$ is above $4A+2=18$ and a multiple of $ab$ removes it. In the fourth, a multiple of $a^{L-1}$ removes the exceptional degree $8(L-1)$. The remaining bound for nonzero $G_4$ is $7+\deg G_4\le11$. To obtain the second equation of (935), use $C_4=[(\mathcal D a)^2/a]_+=4(\mathcal D Y)^2+O(t^{-1})$. Then

$$
3\mathcal D C_4-4\mathcal D^3(Y^2)=-8Y\mathcal D^3Y+O(1).
$$

Dividing by $Y$ gives the precision in the second line of (935).

## Seven equations in four variables

Write $Y=t^4\sum_{n\ge0}s_n t^{-n}$ with $s_0=1$. Retain

$$
\mathbf y=(s_1,s_2,h_0,s_3),\qquad
\text{weights }(1,2,2,3).
\qquad\text{(936)}
$$

Only the terms of $v$ down to $t^{-2}$ enter (934), so both $\rho_i$ are known in these variables. Equating coefficients of $t^{6-n}$ in the first line of (935) determines the following data in order.

* For $0\le n\le3$ the multiplier of $[t^{3-n}]\Xi$ is $4-(3-n)/D$. In particular $x=[t^3]\Xi$ solves $12+4x=3x/D-2/L+2u(4L-1)^2/(DL)$.
* Consequently $x=-2-\theta$, where $\theta=40(4L-1)/((8L-7)(8L+2))$ lies strictly between zero and one for $L\ge6$. For $4\le n\le9$ the multiplier of $s_n$ is $n(n-5+\theta)$, always nonzero.
* Set $s_{10}=-\tfrac12\sum_{i=1}^9 s_i s_{10-i}$ since $Y^2$ has zero coefficient at $t^{-2}$.

Let $F$ denote the left side of the second line of (935). Use its coefficient at $t^{7-n}$ for $0\le n\le4$ to solve for $[t^{4-n}]G_4$ with multiplier $8(L-1)-4+n$. The remaining necessary equations are

$$
[t^{7-n}]F=0\quad(5\le n\le10),\qquad
\sum_{i=0}^9s_i s_{9-i}=0 .
\qquad\text{(938)}
$$

The last tests the coefficient at $t^{-1}$ of $Y^2$. Giving $t$ weight one makes $s_n$ and both solved coefficients indexed by $n$ homogeneous of weight $n$. The seven weights in order are $5,6,7,8,9,10,9$.

## A rank certificate valid at every integer parameter

**[Q0069](../../cases/Q0069.md), Calculation 321.** For every integer $L\ge6$, clear denominators and take primitive integer coefficients in (938), giving polynomials $f_i\in\mathbb Z[L][\mathbf y]$ of weights $w_i$. Let $V_j$ be the column of all monomials $s_1^a s_2^b h_0^c s_3^e$ of weight $j$, in increasing lexicographic order of $(b,c,e)$. Stack the coefficient rows of $V_{12-w_i} f_i$ in the basis $V_{12}$, in order of $i$. The resulting matrix $M$ has 58 rows and 57 columns. At $\mathbf b=(4,6,1,4)$,

$$
\begin{aligned}
\ker M&=\mathop{\mathrm{span}}\nolimits\lbrace V_{12}(\mathbf b),
(\partial_{h_0}V_{12})(\mathbf b)\rbrace,\\
(s_0,\ldots,s_{10})(\mathbf b)&=(1,4,6,4,1,0,\ldots,0).
\end{aligned}
\qquad\text{(939)}
$$

Run [the exact calculation](../../tools/check_ruling.py) with [these dependencies](../../CONTRIBUTING.md). Here is what to check when reproducing it.

1. The program constructs the seven equations over $\mathbb Q(L)$, verifies the degrees, weights and base values, and checks that cleared denominators have no zeros for $L\ge6$ by shifting each factor by six. The respective degrees in $L$ of the integral equations are $11,14,18,23,29,29,23$.
2. Each $f_i$ and its $h_0$ derivative vanish at $\mathbf b$ identically in $L$. The product rule gives two kernel vectors, independent by the entries $s_2^5h_0,s_2^6$.
3. Omit rows 28, 39, 57 and columns 55, 56, counting from zero. Summing the row degrees bounds the determinant degree by 946. Evaluate the **cleared** minor at $0,-1,\ldots,-946$. The initial $j$-th forward difference divided by $(-1)^j j!$ gives the coefficient of $L(L+1)\cdots(L+j-1)$. The program checks the degree bound and all values again. This is exact interpolation of a polynomial.
4. The determinant has degree 938. Divide by its positive content. The function `quotient` gives fourteen factors with powers and checks their product times a remaining polynomial $R$ of degree 389 against this primitive part. Each listed factor has strictly positive coefficients after replacing $L$ by $6+L$.
5. Finally $\gcd(\overline R,L^{229}-L)=1$ over $\mathbb F_{229}$. An integer root of $R$ would reduce to a common root. Thus the minor never vanishes at an integer $L\ge6$, proving rank 55. The two printed hashes identify coefficient lists for comparison across implementations.

**Sign convention.** For each left side of (938) take a common denominator in $L$ with positive leading coefficient, cancel common polynomial factors and divide the integer numerator by its positive content. Keep the resulting sign. The minor divided by its positive content then has negative leading coefficient. Both SHA-256 inputs list the coefficients in **ascending** order starting with the constant, retaining zeros. Use ASCII decimal integers with a minus sign only for negative values, separated by one space, without a trailing newline. The determinant hash uses the primitive minor. The second hash uses $R$ with the same sign convention.

## Intersecting the kernel with the monomial image

A solution of (938) gives

$$
V_{12}(\mathbf y)=\lambda V_{12}(\mathbf b)
+\mu(\partial_{h_0}V_{12})(\mathbf b).
$$

If $\lambda=0$, the entries $s_1^{12},s_2^6,s_3^4$ force $s_1=s_2=s_3=0$. Then $s_2^5h_0$ forces $\mu=0$ and $h_0^6$ forces $h_0=0$.

Otherwise $\lambda=(s_1/4)^{12}$. Put $\gamma=s_1/4$ and divide each variable by $\gamma$ raised to its weight. Now $\lambda=1$ and $s_1=4$. Call the new derivative coefficient $\mu_\ast$. The entries $s_1^{10}s_2,s_1^9s_3$ give $s_2=6,s_3=4$, and $s_1^{10}h_0,s_1^8h_0^2$ give

$$
h_0=1+\mu_\ast,\qquad h_0^2=1+2\mu_\ast .
$$

Thus $\mu_\ast=0$ and the scaled point is $\mathbf b$. Undoing the scaling in (939), the polynomial part of $Y$ is $(t+\gamma)^4$ and the coefficients of $t^{-1}$ through $t^{-4}$ vanish. The zero solution gives the same statement with $\gamma=0$. Since $a=Y^2$ is a polynomial, $a=(t+\gamma)^8$, contradicting squarefreeness.

The derivative in the kernel was essential for the rank count. Its contribution to an actual evaluation is forced to vanish by two monomials. This is how a two-dimensional kernel can exclude all admissible solutions.

## Sources

### MacaulayNull

Kim Batselier, Philippe Dreesen and Bart De Moor. [On the null spaces of the Macaulay matrix](https://doi.org/10.1016/j.laa.2014.07.035). Linear Algebra and its Applications 460 (2014), 259–289. [Author text](https://www.academia.edu/15027778/On_the_null_spaces_of_the_Macaulay_matrix), §§4.1–4.2, Theorem 4.1, Definition 4.2 and the representation by columns on pp. 22–24.
