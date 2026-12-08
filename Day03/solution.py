def printGrid(grid):
    print()
    for row in grid:
        print("".join(map(str, row)))

def load_input(puzzle_file) -> str:
    with open(puzzle_file) as f:
        grid_string = f.read()
    return grid_string

def solution(puzzle_string):
    grid = [row.strip() for row in puzzle_string.splitlines()]
    # printGrid(grid)

    def count(pos, side_len):
        nonlocal grid
        i, j = pos
        if i + side_len >= len(grid) or j + side_len >= len(grid[0]):
            return 0
         
        top_left = grid[i][j]
        top_right = grid[i][j + side_len]
        bottom_left = grid[i + side_len][j]
        bottom_right = grid[i + side_len][j + side_len]

        if top_left == '#' and top_right == '#' and bottom_left == '#' and bottom_right == '#':
            return 1 + count(pos, side_len + 1)
        
        return count(pos, side_len + 1)

    tree_count = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            tree_count += count((row, col), 1)

    return tree_count

def solution_part2(puzzle_string: str):
    grid = [row.strip() for row in puzzle_string.splitlines()]
    # printGrid(grid)

    def count(pos, side_len):
        nonlocal grid
        local_count = 0
        
        i, j = pos

        if i + side_len >= len(grid) or j + side_len >= len(grid[0]):
            return 0
        
        top_left = grid[i][j]
        top_right = grid[i][j + side_len]
        bottom_left = grid[i + side_len][j]
        bottom_right = grid[i + side_len][j + side_len]

        if top_left == '#' and top_right == '#' and bottom_left == '#' and bottom_right == '#':
            local_count += 1

        for rotation in range(1, side_len):
            top_left = grid[i][j + rotation]
            top_right = grid[i + rotation][j + side_len]
            bottom_left = grid[i + side_len - rotation][j]
            bottom_right = grid[i + side_len][j + side_len - rotation]

            if top_left == '#' and top_right == '#' and bottom_left == '#' and bottom_right == '#':
                local_count += 1

        return local_count + count(pos, side_len + 1)

    tree_count = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            tree_count += count((row, col), 1)

    return tree_count

tree_count = solution(load_input("./Day03/input_puzzle.txt"))
print(f"Found {tree_count} Trees in grid.")

tree_count_rotated = solution_part2(load_input("./Day03/input_puzzle.txt"))
print(f"Including rotations: {tree_count_rotated}")