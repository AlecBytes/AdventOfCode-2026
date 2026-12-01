from collections import Counter
def solution_p1(input_file: str):
    with open(input_file) as f:
        Ids = [int(line.strip()) for line in f]

    top_three = [num for num, count in Counter(Ids).most_common(3)]
    # print(top_three)

    solution = 1
    for id in top_three:
        solution = solution * id

    return solution

def solution_p2(input_file: str):
    with open(input_file) as f:
            Ids = [int(line.strip()) for line in f]

    least_common = [num for num, count in Counter(Ids).most_common()[-3:]]
    # print(f"least common: {least_common}")

    solution = 1
    for id in least_common:
        solution = solution * id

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





