from pathlib import Path

with open(Path(__file__).parent / "day4_data.txt") as file:
   inputs = file.readlines()


total = 0
for line in inputs:
    line = line.strip()

    if not line:
        continue

    for i in range(1, len(line)+1): 
        cand = ["?"] * i

        for j in range(0, len(line)):
            if line[j] == '?':
                continue
            box = j % i
            if cand[box] == "?":
                cand[box] = line[j]
            elif cand[box] != line[j]:
                break
        else:
            total += len(cand)
            break
print(total)

with open(Path(__file__).parent / "day4_data.txt") as file:
    lines = file.readlines()
    inputs = ""
    for line in lines:
        line = line.strip()
        inputs += line

total = 0

for i in range(1, len(inputs)+1): 
    cand = ["?"] * i

    for j in range(0, len(inputs)):
        if inputs[j] == '?':
            continue
        box = j % i
        if cand[box] == "?":
            cand[box] = inputs[j]
        elif cand[box] != inputs[j]:
            break
    else:
        total += len(cand)
        break
print(total)