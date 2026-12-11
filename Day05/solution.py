DIGITS = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9'}

def load_puzzle_file(puzzle_file_name):
    with open(puzzle_file_name) as f:
        return f.read()

def get_buttons_from_input(input):
    # TODO support more than one digit button arguments
    buttons: list[list[str]] = []
    button: list[str] = []

    i = 0

    while i < len(input):
        next = i + 1
        if input[i] == '[':
            if input[next] in DIGITS and input[next + 1] != '-':
                button = ['+', input[next]]
                i += 4
            elif input[next] == '*':
                button = ['*', input[next + 1]]
                i += 5
            elif input[next] == '/':
                button = ['/', input[next + 1]]
                i += 5
            elif input[next] in DIGITS and input[next + 1] == '-':
                button = ['>', input[next], input[next + 3]]
                i += 7
            elif input[next] == 'o' and input[next + 1] == 'c':
                button = ['o']
                i += 6
            elif input[next] == 'b' and input[next + 1] == 'k':
                button = ['b']
                i += 7

            buttons.append(button)

    return buttons

def press_btn(number, btn):
    op = btn[0]
    new_number: str = None

    if op == '+':
        if number == '0':
            new_number = btn[1]
        else:
            new_number = number + btn[1]
    elif op == '*':
        new_number = str(int(number) * int(btn[1]))
    elif op == '/':
        new_number = str(int(number) // int(btn[1]))
    elif op == '>':
        new_number = number.replace(btn[1], btn[2])
    elif op == 'o':
        new_number = str(oct(int(number))[2:])
    elif op == 'b':
        if len(number) == 1:
            new_number = '0'
        else:
            new_number = number[:-1]

    return new_number

def solution(puzzle_string):

    btns = get_buttons_from_input(puzzle_string)

    number: str = '0'
    reachable_nums = set()

    for b in btns:
        number = '0'
        result_number = press_btn(number, b)
        reachable_nums.add(result_number)

        for b2 in btns:
            number = '0'
            result_number = press_btn(number, b)
            result_number = press_btn(result_number, b2)
            reachable_nums.add(result_number)
            for b3 in btns:
                number = '0'
                result_number = press_btn(number, b)
                result_number = press_btn(result_number, b2)
                result_number = press_btn(result_number, b3)
                reachable_nums.add(result_number)

    sum = 0 
    for num in reachable_nums:
        sum += int(num)

    return sum

solution_p1 = solution(load_puzzle_file('./Day05/input_puzzle.txt'))
print(f"Solution Part 1: {solution_p1}")

