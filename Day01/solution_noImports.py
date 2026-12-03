def solution_p1(input_file: str):
    with open(input_file) as f:
        Ids = [int(line.strip()) for line in f]

    Id_counts = dict.fromkeys(Ids, 0)

    for id in Ids:
        Id_counts[id] += 1
    # print(Id_counts)

    solution = 1

    for _ in range(3):
        most_common_id = max(Id_counts, key=Id_counts.get)
        solution = solution * most_common_id
        Id_counts.pop(most_common_id)

    return solution

def solution_p2(input_file: str):
    with open(input_file) as f:
            Ids = [int(line.strip()) for line in f]

    counts = dict.fromkeys(Ids, 0)
    for id in Ids:
         counts[id] += 1
    # print(counts)

    solution = 1

    for _ in range(3):
         least_common_id = min(counts, key=counts.get)
         solution *= least_common_id
         counts.pop(least_common_id)

    return solution

example_1 = "./Day 01/input1_example.txt"
example_1_solution = solution_p1(example_1)
print(f"\nExample solution part 1: {example_1_solution}")

problem_1 = "./Day 01/input1.txt"
solution_1 = solution_p1(problem_1)
print(f"Solution part 1: {solution_1}")

example_2 = "./Day 01/input1_example.txt"
example_2_solution = solution_p2(example_2)
print(f"\nExample solution part 2: {example_2_solution}")

problem_2 = "./Day 01/input1.txt"
solution_2 = solution_p2(problem_2)
print(f"Solution part 2: {solution_2}\n")
