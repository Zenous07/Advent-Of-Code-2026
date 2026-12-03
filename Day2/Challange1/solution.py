def FulminatingFarmland(s):
    pattern="roygbv"
    l=0
    steps=0
    totalSteps=0
    for r in range(len(s)):
        while pattern[l]!=s[r]:
            l=(l+1)%6
            steps+=1
        totalSteps+=steps
        l=(l+1)%6
        steps=1
    return totalSteps


from pathlib import Path
with open(Path(__file__).parent / "input.txt") as f:
    s = f.read().strip()
print(FulminatingFarmland(s))