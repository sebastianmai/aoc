from pathlib import Path
from collections import Counter

with open(Path(__file__).parent / "day1_data.txt") as file:
    lines = [int(line.rstrip()) for line in file]


cnt = Counter(lines)
mostCom = cnt.most_common()
leastCom = mostCom[:-4:-1] 

  
print(mostCom[0][0] * mostCom[1][0] * mostCom[2][0])

print(leastCom[0][0] * leastCom[1][0] * leastCom[2][0])

