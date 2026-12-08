def print_instructions(instructions: list[str]):
    for instruction in instructions:
        print("".join(map(str, instruction)))

def min_instructions(barcode: str) -> int:
    for instruction_count in range(1, len(barcode) + 1):
        instructions: list[str] = [None] * instruction_count
        valid_instructions = True

        for i, color in enumerate(barcode):
            if color == '?':
                continue

            instruction_slot = i % instruction_count

            if instructions[instruction_slot] is None:
                instructions[instruction_slot] = color
                continue
            elif instructions[instruction_slot] == color:
                continue
            elif instructions[instruction_slot] != color:
                valid_instructions = False
                break

        if valid_instructions:
            return len(instructions)
            
    return -1
        
def solution(puzzle_string: str) -> int:
    total = 0
    instructions = [line.strip() for line in puzzle_string.splitlines()]
    # print_instructions(instructions)

    for barcode in instructions:
        if min_instructions == -1:
            print(f"Failed to find min instructions for {barcode}")
            return -1
        else:
            total += min_instructions(barcode)

    return total

def load_input(puzzle_file):
     with open(puzzle_file) as f:
        return f.read()

def load_input_p2(puzzle_file):
    with open(puzzle_file) as f:
        return "".join(f.read().splitlines())

# instructions_required = solution(load_input("./Day04/input_example.txt"))
instructions_required = solution(load_input("./Day04/input_puzzle.txt"))
print(f"\nInstructions required: {instructions_required}")

instructions_required = solution(load_input_p2("./Day04/input_puzzle.txt"))
print(f"Part 2 Instructions required: {instructions_required}")
