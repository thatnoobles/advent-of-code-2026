WAYPOINTS = ["r", "o", "y", "g", "b", "v"]
WAYPOINT_PRIORITY = ["r", "v", "b", "g", "y", "o"]


def distance(curr_absolute_pos: int, next_step_type: str):
    curr_cycle_pos = curr_absolute_pos % len(WAYPOINTS)
    next_cycle_pos = WAYPOINTS.index(next_step_type)

    return next_cycle_pos - curr_cycle_pos \
        if next_cycle_pos > curr_cycle_pos \
        else len(WAYPOINTS) - curr_cycle_pos + next_cycle_pos


with open("input.txt", "r") as file:
    program = file.read()

available_steps = {}

for step in program:
    if step not in available_steps:
        available_steps[step] = 0
    available_steps[step] += 1

# We maximize distance travelled by going backwards in the rainbow, starting with red.
# If we start at red, doing all "r" moves will one complete cycle each (the highest
# possible in one move). The next biggest move would be one complete cycle minus one
# space; in our case "v" would give us that. All subsequent "v"s would then move by
# one cycle each until we run out of those, then move onto "b", and so on.

# This solution assumes that the instruction set contains the same color we start on.
total_distance = available_steps[WAYPOINT_PRIORITY[0]] * len(WAYPOINTS)
prev_step = "r"

for i in range(1, len(WAYPOINT_PRIORITY)):
    curr_step_type = WAYPOINT_PRIORITY[i]

    if curr_step_type not in available_steps:
        continue

    # The first step for a group of instructions is less than one full cycle, and the
    # instructions may not contain every color.
    first_step_distance = distance(total_distance, curr_step_type)
    all_step_distance = \
        (len(WAYPOINTS) * (available_steps[curr_step_type] - 1)) + first_step_distance

    total_distance += all_step_distance
    

print(total_distance)