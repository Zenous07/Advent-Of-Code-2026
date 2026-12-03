def FulminatingFarmland(s):
    d=dict()
    for i in s:
        if i in d:
            d[i]+=1
        else:
            d[i]=1
    newS=""
    if "r" in d:
        newS+="r"*d["r"]
    if "v" in d:
        newS+="v"*d["v"]
    if "b" in d:
        newS+="b"*d["b"]
    if "g" in d:
        newS+="g"*d["g"]
    if "y" in d:
        newS+="y"*d["y"]
    if "o" in d:
        newS+="o"*d["o"]

    pattern="roygbv"
    l=0
    steps=0
    totalSteps=0
    for r in range(len(newS)):
        l = (l + 1) % 6
        steps = 1
        while pattern[l]!=newS[r]:
            l=(l+1)%6
            steps+=1
        #print(totalSteps)
        totalSteps+=steps

    return totalSteps

from pathlib import Path
with open(Path(__file__).parent / "input.txt") as f:
    s = f.read().strip()
print(FulminatingFarmland(s))