# Exact counterexamples to the all-orders dumbbell conjecture

## 1. Definition and statement

For a simple connected graph $G$, its edge-Wiener index here is $W(L(G))$, the Wiener index of its line graph: the sum of line-graph distances over unordered pairs of distinct edges of $G$. In particular, incident distinct edges are at distance one, not zero.

Knor, Škrekovski and Tepeh proposed in Conjecture 7.9 (2016), restated in Conjecture 10.2 (2024), that a dumbbell graph attains the maximum $W(L(G))$ over graphs of any given order.

A dumbbell $D(a,b,\ell)$ in this proof has disjoint complete graphs of orders $a,b\ge1$, with one vertex designated on each side, connected by a path of $\ell\ge1$ edges whose internal vertices lie outside the cliques. Its order is $n=a+b+\ell-1$. Allowing order-one cliques enlarges the comparison family if only larger cliques are intended; the complete graph is not a dumbbell under the two-disjoint-clique definition for $n\ge3$.

## 2. Complete graph formula

Two distinct edges of $K_n$ either share an endpoint (distance one in the line graph) or have disjoint endpoints (distance two). Each three-element vertex subset gives three incident edge pairs, while each four-element subset gives three disjoint edge pairs. Thus

$$
C(n):=W(L(K_n))=3\binom n3+6\binom n4.
$$

Throughout, a binomial coefficient is zero when its nonnegative upper argument is smaller than its lower argument.

## 3. Dumbbell formula

Write

$$
A=\binom a2,\quad B=\binom b2,\quad X=\binom{a-1}2,\quad Y=\binom{b-1}2.
$$

The two cliques have $A$ and $B$ edges, of which $X$ and $Y$ respectively do not touch the designated attachment vertex. The edge set is partitioned into the left clique edges, the right clique edges and the $\ell$ connecting-path edges.

- Pairs within a clique contribute $C(a)$ or $C(b)$, by Section 2. The connecting path produces no shortcuts.
- Pairs within the path contribute $(\ell^3-\ell)/6$, the Wiener index of its line graph $P_\ell$.
- Number the path edges starting at the left attachment. An edge of the left clique is at distance $j$ from path edge $j$ if it touches the attachment, and $j+1$ otherwise. Thus the left clique–path contribution is $A\ell(\ell+1)/2+X\ell$. The right contribution is $B\ell(\ell+1)/2+Y\ell$.
- One left clique edge and one right clique edge are at distance $\ell+1$ plus one for each edge not incident to its designated attachment. These pairs contribute $AB(\ell+1)+XB+YA$.

These classes exhaust all unordered edge pairs, giving the exact formula

$$
\boxed{
W(L(D(a,b,\ell)))=C(a)+C(b)+\frac{\ell^3-\ell}{6}
+(A+B)\frac{\ell(\ell+1)}2+(X+Y)\ell
+AB(\ell+1)+XB+YA.}
$$

## 4. Exhaustive parameter comparison

By symmetry, it is enough to take integers $1\le a\le b$ with $a+b\le n$. Then $\ell=n-a-b+1$ is uniquely determined and positive. All dumbbell graphs as defined above are represented, though some parameter choices may describe isomorphic graphs when a clique is a singleton or an edge.

There are $\lfloor n^2/4\rfloor$ such parameter pairs. Indeed, for each $1\le a\le \lfloor n/2\rfloor$, there are $n-2a+1$ choices of $b$. Summing yields the stated count.

For each $n=3,\ldots,163$, the accompanying verifier computes the maximum $M(n)$ of the boxed formula using exact integer arithmetic, records every maximizing parameter triple, and compares this maximum with $C(n)$. It also checks the formula by constructing small dumbbells explicitly, constructing their line graphs, and summing all shortest-path distances by breadth-first search.

The full results in results.csv establish $C(n)>M(n)$ at all 160 orders $3\le n\le162$. At the upper endpoint the unique maximizing parameter triple up to exchanging the cliques is $(a,b,\ell)=(67,67,29)$:

$$
C(162)=167968080,\qquad M(162)=167678050,
$$

and the difference is $290030>0$. There are 6,561 parameter pairs at this order. At order 163, $(67,68,29)$ attains $M(163)=172736923>C(163)=172180323$.

Thus every order in the stated range admits a graph that beats every member of the proposed extremal family. The original all-orders conjecture is false. The verification is a finite, exhaustive parameter enumeration with exact arithmetic, not a search over all connected graphs.

For the smallest counterexample, at order three the only connected dumbbell up to isomorphism is $P_3$; its line graph has Wiener index 1, whereas $L(K_3)=K_3$ has Wiener index 3.

## 5. Scope

The comparison does not prove $K_n$ globally maximizes the edge-Wiener index. It also does not show that 162 is an ultimate cutoff for failures, or disprove a sufficiently-large-order reformulation. Historical priority remains unconfirmed.

## References

M. Knor, R. Škrekovski and A. Tepeh, *Mathematical aspects of Wiener index*, Ars Mathematica Contemporanea (2016), Conjecture 7.9.
https://dlib.si/stream/URN%3ANBN%3ASI%3ADOC-IQX3HB6W/559c64df-25b6-4c59-861b-d26f0e4f8eb7/PDF

M. Knor, R. Škrekovski and A. Tepeh, *Selected topics on Wiener index*, Ars Mathematica Contemporanea 24 (2024), #P4.07, Conjecture 10.2.
https://dirros.openscience.si/Dokument.php?id=29457&lang=slv#page=23
