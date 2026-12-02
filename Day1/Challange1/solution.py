import heapq
def dustyShedMax(ids):
    d=dict()
    for i in ids:
        if i in d:
            d[i]+=1
        else:
            d[i]=1

    heap=[]
    for k,v in d.items():
        heapq.heappush(heap,(-v,k))

    res=1
    for _ in range(3):
        if heap:
            temp=heapq.heappop(heap)
            res*=temp[1]
    print(res)

from pathlib import Path
with open(Path(__file__).parent / "input.txt") as f:
    ids = [int(line) for line in f.read().split()]
dustyShedMax(ids)