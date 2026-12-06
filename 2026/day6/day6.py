from pathlib import Path

with open(Path(__file__).parent / "day6_data.txt") as file:
    input = [line.strip() for line in file.readlines()]

res = {}

for item in input:
    key, neigh = item.split("-")
    neigh = set(neigh.split(","))

    res.update({key: neigh})

print(res)

for k, v in list(res.items()):
    for value in v:
        if value in res.keys():
            res[value].add(k)
        else:
            res[value] = {k}




while len(res) > 1:
    outer_shell = [k for k,v in res.items() if len(v) < 4]

    res = {k: v for k, v in res.items() if k not in outer_shell}

    # update neighbors:
    res = {k: {value for value in v if value in res} for k, v in res.items()}

print(res.keys())