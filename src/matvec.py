from read_matrix import read_path, get_value
shape, sparse = read_path("tests/tiny.txt")
print(shape) #(2, 3)
print(sparse) #{(0, 0): 2, (0, 2): -1, (1, 1): 3}

grid = []
for i in range(shape[0]):
    row = []
    for j in range(shape[1]):
        value = get_value(sparse, i, j)
        row.append(value)
    grid.append(row)
x = [4, 5, 6]
print(grid)

def matvec(grid, x):
    if len(grid[0]) != len(x):
        raise ValueError("Vector length must match the number of columns")
    result = []
    for i in range(len(grid)):
        row_sum = 0
        for j in range(len(grid[i])):
            row_sum += grid[i][j] * x[j]
        result.append(row_sum)
    return result

assert matvec(grid, x) == [2, 15]

new_grid = []
for row in grid:
    new_grid.append(row.copy())
new_grid[1] = [0, 0, 0]
assert matvec(new_grid, x) == [2, 0]

try:
    matvec(grid, [4, 5])
    assert False, "Expected ValueError"
except ValueError:
    pass
print("All tests passed")