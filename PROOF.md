# Strong particle-loss resistance in qubits for every fixed survivor count

**Byline:** Chain.Ren · Independent research  
**Version:** [proof-v1.0.0](https://github.com/Asakitan/fixed-survivor-qubit-resistance/releases/tag/proof-v1.0.0) · 2026-11-27 (Australia/Sydney). OpenAI Codex contributed to the construction, proof, exposition and example certificates.

**Theorem.** For every fixed integer $k\ge2$ there exists $N_0(k)$ such that, for *each* $N\ge N_0(k)$, a pure permutation-symmetric $N$-qubit state is genuinely multipartite entangled (GME) on every surviving set of at least $k$ qubits, and fully separable on every surviving set of at most $k-1$ qubits. Thus it is strongly $(N-k)$-resistant in the sense of [Zhang–Han–Shi–Zhang](https://arxiv.org/abs/2505.06567). GME means that the density operator is not a convex combination of pure states each product across some nontrivial bipartition. The construction fixes local dimension two, not a dimension growing with the particle count. Its threshold is existential; the argument does not cover every small $N$ or a prescribed $k$ growing with $N$.

[Quinta and André, Corollary 2 and Conclusion](https://arxiv.org/html/2610.33160v1) settle unrestricted local dimension and explicitly ask about qubits. The theorem here addresses that question in the fixed-survivor regime.

## The construction

Put $h=\lfloor k/2\rfloor$. Take the $h$ interior nodes $p_i=i/(h+1)$, $1\le i\le h$. When $k$ is odd also add the node $0$. Write $S$ for the resulting set and $s=|S|$. Let $D^N_w$ be the normalized equal superposition of all $N$-bit computational strings of Hamming weight $w$. Our state is
$$
|\Psi_N\rangle=\frac1{\sqrt{s}}\sum_{p\in S}|D^N_{\lfloor Np\rfloor}\rangle .
$$
For large enough $N$, distinct displayed weights differ by more than $k$. Tracing down to $r\le k$ qubits then annihilates every cross term: two strings with the same traced-out substring can differ in total weight by at most $r$. The surviving density matrix is diagonal in the symmetric Dicke basis, and its excitation number is distributed as sampling $r$ bits without replacement from a population of $N$ holding $w$ ones, averaged uniformly over the chosen $w$'s.

## Separability as a truncated moment condition

For $r$ surviving qubits set $m_0=1$ and let $m_j$ be the probability that $j$ specified sites all have outcome one in the computational basis. For $0\le j\le r\le k$,
$$
m_j=\frac1s\sum_{p\in S}\frac{(\lfloor Np\rfloor)_j}{(N)_j},\qquad
(t)_j=t(t-1)\cdots(t-j+1).
$$
For a symmetric Dicke-diagonal $r$-qubit state, full separability is equivalent to
$$
(m_1,\ldots,m_r)\in C_r:=\operatorname{conv}\{(t,t^2,\ldots,t^r):0\le t\le1\}.
$$
Indeed each pure product vector in any separable decomposition must be in the symmetric support, so is $|\phi\rangle^{\otimes r}$ up to phase, with one-site probability $t=|\langle1|\phi\rangle|^2$. Its moments are $t^j$. Conversely, for a representing measure on $[0,1]$, mix $|\phi_{t,\varphi}\rangle^{\otimes r}$ where $|\phi_{t,\varphi}\rangle=\sqrt{1-t}|0\rangle+e^{i\varphi}\sqrt{t}|1\rangle$, using the measure on $t$ and a uniform phase. The result is Dicke-diagonal with the desired moments. These determine the whole state: if $b_a$ is the probability of weight $a$, then $m_j=\sum_{a=j}^r b_a(a)_j/(r)_j$, an invertible triangular relation. This is the binomial-mixture separability criterion, expressed in factorial moments.

In the symmetric support a biseparable state is already fully separable. To see this, any pure cut-product component of such a mixture must itself lie in the symmetric subspace (positivity of the decomposition). Its one-site density matrix $\tau$ is the same at every site. Picking sites on opposite sides of the cut gives a two-site marginal $\tau\otimes\tau$ supported on the symmetric two-site space. Its antisymmetric weight is $(1-\operatorname{Tr}\tau^2)/2=0$. Therefore $\tau$ is pure, and the component factors across *every* site. This also proves the product-vector assertion above. The argument concerns $r\ge2$; one-qubit states are fully separable by convention.

## Lower degrees: strict interior survives finite sampling

Take $r=k-1$. As $N\to\infty$, the moment vector tends to the equal mixture of the moment-curve points at the nodes in $S$. This mixture lies in the **interior** of $C_r$. The body is compact and full-dimensional by the Vandermonde determinant on $r+1$ distinct nodes. If the mixture were on its boundary, a supporting hyperplane would give a nonzero real polynomial of degree at most $r$ nonnegative on $[0,1]$ with zero average on $S$. It would have to vanish at *every* node. Interior roots of a nonnegative polynomial have even multiplicity. The minimum total multiplicity would be $2h=k$ for even $k$; it would be $2h+1=k$ for odd $k$, counting the extra endpoint root once. Both contradict $r=k-1$. Thus the actual finite-$N$ vector is inside $C_{k-1}$ for every sufficiently large $N$. Its marginal and all smaller marginals are fully separable.

## Degree $k$: the finite-population correction points outside

Take the explicit nonnegative polynomial
$$
q(t)=t^{k\bmod 2}\prod_{i=1}^h(t-p_i)^2.
$$
It vanishes at every node in $S$, and $q''(p_i)>0$ at each interior node. Let the linear functional $L_N$ on degree-$k$ polynomials send $t^j$ to $m_j$. Any point of the moment body at degree $k$ must have $L_N(q)\ge0$.

For a fixed interior node $p$ write $w=\lfloor Np\rfloor$ and $v=w/N$. Expanding the finite products in $1/N$ gives, for $j\ge2$,
$$
\frac{(w)_j}{(N)_j}=v^j-\frac{j(j-1)}{2N}(1-v)v^{j-1}+O_k(N^{-2}).
$$
Indeed the numerator after division by $N^j$ is $\prod_{a=0}^{j-1}(v-a/N)=v^j-\binom j2 v^{j-1}/N+O_k(N^{-2})$; the same calculation with $v=1$ gives the denominator. The formula is exact without the correction for $j=0,1$. By linearity, the node contribution to $L_N(q)$ is
$$
q(v)-\frac{v(1-v)}{2N}q''(v)+O_k(N^{-2})
=-\frac{p(1-p)}{2N}q''(p)+O_k(N^{-2}).
$$
The last step uses the double root $q(p)=q'(p)=0$ and $|v-p|\le1/N$. If included, the endpoint node has $w=0$, so contributes exactly $q(0)=0$. Consequently
$$
L_N(q)=-\frac1{2sN}\sum_{i=1}^h p_i(1-p_i)q''(p_i)+O_k(N^{-2})<0
$$
for every sufficiently large $N$. The $k$-qubit marginal is outside $C_k$, hence nonseparable and, by symmetry, GME. Any marginal of size greater than $k$ remains supported on its symmetric subspace. If it were biseparable it would be fully separable, forcing its $k$-qubit marginal to be fully separable. This proves the full threshold, including genuine entanglement of the initial pure state. ∎

## Two finite certificates

For $N=256$, both $k=6$ and $k=7$ work. For $k=6$ take weights $64,128,192$. A positive measure matching $m_0,\ldots,m_5$ exists on the six nodes $(16,56,87,131,158,165)/200$, while $L_{256}(q)=-53889131/6317705180160$. For $k=7$ take weights $0,64,128,192$. The seven nodes $(1,2,56,73,131,144,200)/200$ match through degree six with positive weights, while $L_{256}(q)=-53889131/16847213813760$. [verify.py](verify.py) solves each indicated Vandermonde system over the rationals, checks all resulting probabilities and moments, and independently evaluates the sign-excluding polynomial. The all-$k$ theorem does not rely on these cases.
