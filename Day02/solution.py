from collections import Counter

WAYPOINTS = list('roygbv')

def distance(start_waypoint, target_waypoint):
        distance = 0
        current_pos = WAYPOINTS.index(start_waypoint)

        while True:
            current_pos = (current_pos + 1) % len(WAYPOINTS)
            distance += 1
            if WAYPOINTS[current_pos] == target_waypoint:
                 break

        return distance

def solution(input_file: str):
    with open(input_file) as f:
        program = list(f.read().strip())


    # print(WAYPOINTS)
    # print(program)
    # print(current_waypoint)
    
    current_waypoint = WAYPOINTS[0]
    total_distance = 0
    for waypoint in program:
        total_distance += distance(current_waypoint, waypoint)
        current_waypoint = waypoint

    return total_distance

def find_max_target_color(start_color: str, available_targets: dict):
        max_target_color = None
        max_next_step = 0
        for target in available_targets:
            next_distance = distance(start_color, target)

            if next_distance > max_next_step:
                max_next_step = next_distance
                max_target_color = target
        return max_target_color, max_next_step

def solution_p2(input_file: str):
    with open(input_file) as f:
          program = list(f.read().strip())

    usable_colors = Counter(program)

    current_waypoint = WAYPOINTS[0]
    total_distance = 0

    while usable_colors:
        max_target_color, max_next_step = find_max_target_color(current_waypoint, usable_colors)

        usable_colors[max_target_color] -= 1
        if usable_colors[max_target_color] == 0:
             usable_colors.pop(max_target_color)
        total_distance += max_next_step
        current_waypoint = max_target_color
    
    return total_distance

example = "./Day02/input1_example-b.txt"
solution_example = solution(example)
print(f"\nPart 1 Solution example: {solution_example}")

puzzle = "./Day02/input_puzzle.txt"
solution_p1 = solution(puzzle)
print(f"Part 1 Solution: {solution_p1}\n")

example = "./Day02/input2_example.txt"
solution2_example = solution_p2(example)
print(f"\nPart 2 Solution example: {solution2_example}")

puzzle = "./Day02/input_puzzle.txt"
solution_p2 = solution_p2(puzzle)
print(f"Part 2 Solution: {solution_p2}\n")