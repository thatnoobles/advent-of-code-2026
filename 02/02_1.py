WAYPOINTS = ["r", "o", "y", "g", "b", "v"]

with open("input.txt", "r") as file:
    program = file.read()

total_distance = 0
for step in program:
    curr_cycle_pos = total_distance % len(WAYPOINTS)
    next_cycle_pos = WAYPOINTS.index(step)

    step_distance = next_cycle_pos - curr_cycle_pos \
        if next_cycle_pos > curr_cycle_pos \
        else len(WAYPOINTS) - curr_cycle_pos + next_cycle_pos

    total_distance += step_distance

print(total_distance)