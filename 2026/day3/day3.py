from pathlib import Path

inp = []

with open(Path(__file__).parent / "day3_data.txt") as file:
    for line in file:
        inp.append(list(line.strip()))

row_length = len(inp[0])
list_length = len(inp)

def check_hashtag(i, j):
    return True if inp[i][j] == '#' else False

def get_squares(i, j):
    count = 0

    max_size = min(list_length - i, row_length - j)

    for s in range(2, max_size + 1):
        d = s - 1  # distance to the opposite corner

        if (check_hashtag(i, j + d) and
                check_hashtag(i + d, j) and
                check_hashtag(i + d, j + d)):
            count += 1

    return count


total_count = 0

for i in range(len(inp)):
    for j in range(len(inp[i])):
        if inp[i][j] == '#':
            total_count += get_squares(i, j)

print(total_count)



# ---------- Part 2: squares at any rotation (AI MADE NO CLUE HOW THAT GOES)----------

trees = [(i, j) for i in range(list_length) for j in range(row_length) if inp[i][j] == '#']
tree_set = set(trees)

part2_count = 0

for (r1, c1) in trees:
    for (r2, c2) in trees:
        # side vector from tree 1 to tree 2
        dr = r2 - r1
        dc = c2 - c1

        # every square has 4 side vectors (one per rotation);
        # only count the one with dr > 0 and dc >= 0, so each square is counted once
        if dr <= 0 or dc < 0:
            continue

        # turn the side vector by 90 degrees to get the other two corners
        r3, c3 = r2 - dc, c2 + dr
        r4, c4 = r1 - dc, c1 + dr

        if (r3, c3) in tree_set and (r4, c4) in tree_set:
            part2_count += 1

print(part2_count)
