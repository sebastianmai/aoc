from pathlib import Path
from collections import Counter

with open(Path(__file__).parent / "day2_data.txt") as file:
   inputs = file.read().strip()

def counting_func(input):
    lookup = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    }

    count = 0
    for i in range(len(input)):

        if i == 0:
            distance = lookup[input[i]]
        else:
            current_color = lookup[input[i-1]]
            next_color = lookup[input[i]]
            distance = (next_color - current_color) % 6

        if distance == 0:
            distance = 6
        count += distance
    return count


print(counting_func(inputs))

count = 0
order = ["r", "v", "b", "g", "y", "o"]
c = Counter(inputs)
print(c.total)
inp = ""

for t in order:
    inp = inp + t * c[t]

print(counting_func(inp))