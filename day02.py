#!python

def wander(program):
    waypoints = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    total_distance = 0
    current = 'r'
    for instruction in program:
        pos_current = waypoints[current]
        pos_next = waypoints.get(instruction)
        if pos_next is None:
            continue
        advance = pos_next - pos_current
        if advance < 1:
            advance += 6
        total_distance += advance
        current = instruction
    return total_distance

with open("input.txt", "r") as file:
    contents = file.read()

print("Total distance:", wander(list(contents)))

waypoint_counts = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
for instruction in list(contents):
    if waypoint_counts.get(instruction) is not None:
        waypoint_counts[instruction] += 1
new_program = []
for w in ['r', 'v', 'b', 'g', 'y', 'o']:
    if waypoint_counts[w]:
        new_program.extend([w] * waypoint_counts[w])

print("Total distance reordered:", wander(new_program))
