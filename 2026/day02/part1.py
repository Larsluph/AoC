with open("input.txt", encoding='ascii') as f:
    program = list(f.read().strip())

travelled_distance = 0
WAYPOINTS = 'roygbv'
WAYPOINTS_ROLLED = WAYPOINTS * 2  # Add pattern twice so that we don't have to manually handle rollover

for instruction in program:
    current_pos = travelled_distance % len(WAYPOINTS)
    next_pos = WAYPOINTS_ROLLED.index(instruction, current_pos+1)
    diff = next_pos - current_pos
    travelled_distance += diff

print(travelled_distance)
