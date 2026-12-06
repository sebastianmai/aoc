from pathlib import Path
import re

with open(Path(__file__).parent / "day5_data.txt") as file:
    input = file.read().strip().split(" ")

print(input)

def parse_button(button: str, val: int) -> int:

    button = button.strip("[]")

    if "bksp" in button:
        if val >= 10:
            return int(str(val)[:-1])
        else:
            return 0
    elif "oct" in button:
        return int(oct(val)[2:])
    elif "->" in button:
        start, repl = button.split("->")
        return int(str(val).replace(start, repl))
    elif "/" in button:
       return int(val / int(button[1:]))
    elif "*" in button: 
        return val * int(button[1:])

    return int(button) if val == 0 else int(str(val) + button)


current_states = {0}

for level in range(3):
    next_states = set()

    for state in current_states:
        for button in input:
            new_state = parse_button(button, state)
            next_states.add(new_state)

    current_states = next_states

print(sum(current_states))


seen = {0}
frontier = {0}

while frontier:
    next_frontier = set()
    for state in frontier:
        for button in input:
            new_state = parse_button(button, state)
            if new_state < 10000 and new_state not in seen:
                seen.add(new_state)
                next_frontier.add(new_state)
    frontier = next_frontier

print(sum(seen))