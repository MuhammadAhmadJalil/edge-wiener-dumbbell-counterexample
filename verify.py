"""Exact integer comparisons and independent small-graph BFS checks."""
from collections import deque
from itertools import combinations
from math import comb
from pathlib import Path
import csv
import io


def choose(n,k):
    return comb(n,k) if n>=k else 0


def complete(n):
    return 3*choose(n,3)+6*choose(n,4)


def dumbbell(a,b,ell):
    assert min(a,b,ell)>=1
    A,B=choose(a,2),choose(b,2)
    X,Y=choose(a-1,2),choose(b-1,2)
    return (complete(a)+complete(b)+(ell**3-ell)//6
            +(A+B)*ell*(ell+1)//2+(X+Y)*ell
            +A*B*(ell+1)+X*B+Y*A)


def parameters(n):
    for a in range(1,n//2+1):
        for b in range(a,n-a+1):
            yield a,b,n-a-b+1


def max_dumbbell(n):
    best=-1
    winners=[]
    count=0
    for a,b,ell in parameters(n):
        x=dumbbell(a,b,ell)
        count+=1
        if x>best:
            best,winners=x,[(a,b,ell)]
        elif x==best:
            winners.append((a,b,ell))
    assert count==n*n//4
    return best,winners,count


def dumbbell_edges(a,b,ell):
    edges=list(combinations(range(a),2))
    edges+=list(combinations(range(a,a+b),2))
    path=[0,*range(a+b,a+b+ell-1),a]
    edges.extend(zip(path,path[1:]))
    return edges


def wiener_line_bfs(edges):
    """Explicit line graph; all ordered BFS distance sums divided by two."""
    adj=[[] for _ in edges]
    endpoints=[set(e) for e in edges]
    for i,j in combinations(range(len(edges)),2):
        if endpoints[i]&endpoints[j]:
            adj[i].append(j)
            adj[j].append(i)
    total=0
    for i in range(len(adj)):
        dist={i:0}
        q=deque([i])
        while q:
            v=q.popleft()
            for w in adj[v]:
                if w not in dist:
                    dist[w]=dist[v]+1
                    q.append(w)
        assert len(dist)==len(adj)
        total+=sum(dist.values())
    assert total%2==0
    return total//2


def rows():
    for n in range(3,164):
        best,winners,count=max_dumbbell(n)
        c=complete(n)
        yield [n,c,best,c-best,count,";".join(f"{a}:{b}:{ell}" for a,b,ell in winners)]


def csv_text(data):
    f=io.StringIO(newline="")
    writer=csv.writer(f,lineterminator="\n")
    writer.writerow(["n","complete_index","max_dumbbell_index","gap",
                     "parameter_pairs","maximizers_a_b_path_edges"])
    writer.writerows(data)
    return f.getvalue()


def main():
    checks=0
    for n in range(3,11):
        assert wiener_line_bfs(list(combinations(range(n),2)))==complete(n)
        for a,b,ell in parameters(n):
            assert wiener_line_bfs(dumbbell_edges(a,b,ell))==dumbbell(a,b,ell)
            checks+=1
    print(f"Independent explicit line-graph BFS checks: {checks} dumbbells and 8 complete graphs.")
    data=list(rows())
    assert csv_text(data)==Path(__file__).with_name("results.csv").read_text()
    assert all(r[3]>0 for r in data if r[0]<=162)
    assert data[-2]==[162,167968080,167678050,290030,6561,"67:67:29"]
    assert data[-1]==[163,172180323,172736923,-556600,6642,"67:68:29"]
    print(f"Exact parameter pairs checked (orders 3-163): {sum(r[4] for r in data)}")
    print("All 160 orders 3-162 have strictly positive gaps.")
    print("n | K_n | best dumbbell | gap | pairs | maximizing a:b:path length")
    for r in data[-5:]:
        print(" | ".join(map(str,r)))
    print("All exact checks passed. No global maximizer claim is made.")


if __name__=="__main__":
    main()
