# Counterexamples to the maximum edge-Wiener index dumbbell conjecture

For every integer $3\le n\le162$, the complete graph $K_n$ has strictly greater edge-Wiener index than **every** $n$-vertex dumbbell graph, refuting the all-orders conjecture of Knor, Škrekovski and Tepeh.

## Sources

- Martin Knor, Riste Škrekovski and Aleksandra Tepeh, *Mathematical aspects of Wiener index*, Ars Mathematica Contemporanea (2016), Conjecture 7.9. [Author paper](https://dlib.si/stream/URN%3ANBN%3ASI%3ADOC-IQX3HB6W/559c64df-25b6-4c59-861b-d26f0e4f8eb7/PDF).
- The same authors, *Selected topics on Wiener index*, Ars Mathematica Contemporanea 24 (2024), #P4.07, Conjecture 10.2. [Paper](https://dirros.openscience.si/Dokument.php?id=29457&lang=slv#page=23).

Both statements propose that a dumbbell attains the maximum line-graph Wiener index among graphs on $n$ vertices. Here a dumbbell consists of two disjoint nonempty cliques connected by a path, as described in the references.

## Results

| Order | Complete graph | Maximum over dumbbells | Difference |
|---:|---:|---:|---:|
| 159 | 155,794,083 | 153,137,999 | 2,656,084 |
| 160 | 159,775,920 | 157,868,000 | 1,907,920 |
| 161 | 163,833,600 | 162,703,395 | 1,130,205 |
| 162 | 167,968,080 | 167,678,050 | 290,030 |
| 163 | 172,180,323 | 172,736,923 | −556,600 |

At order 162 the maximizing parameters are clique orders 67 and 67 with a connecting path of length 29 edges. All 6,561 unordered pairs of positive clique orders with sum at most 162 were tested.

The case $n=163$ is included as a boundary check: a dumbbell then beats the complete graph, so the comparison no longer provides a counterexample at that order.

## Reproduce

Python 3.10+, standard library only.

~~~sh
python verify.py
~~~

- [PROOF.md](PROOF.md): exact formulas, derivations, and scope.
- [verify.py](verify.py): integer enumeration over all dumbbell parameters, with independent shortest-path checks on small graphs.
- [results.csv](results.csv): complete per-order results and maximizing parameter pairs.
- [results.txt](results.txt): recorded verifier output.

This establishes 160 orders for which no dumbbell globally maximizes the index. It does not determine the global maximizer at those orders, prove that 162 is the last possible failure, or resolve a modified conjecture restricted to sufficiently large orders. Historical priority has not been established.
