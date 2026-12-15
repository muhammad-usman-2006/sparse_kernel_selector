from read_matrix import read_path, get_value
import numpy as np
from scipy import sparse as sp

shape, sparse = read_path("tests/tiny.txt")

grid = []
for i in range(shape[0]):
    row = []
    for j in range(shape[1]):
        value = get_value(sparse, i, j)
        row.append(value)
    grid.append(row)

x = [4, 5, 6]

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

try:
    matvec(grid, [4, 5])
    assert False, "Expected ValueError"
except ValueError:
    pass

A = np.array(grid)
x = np.array(x)

grid_csr = sp.csr_matrix(A)
grid_csc = sp.csc_matrix(A)

assert np.array_equal(grid_csr.toarray(), A)
assert np.array_equal(grid_csc.toarray(), A)

original_mult = matvec(grid, x)
mult = A @ x
csr_mult = grid_csr @ x
csc_mult = grid_csc @ x

assert np.array_equal(mult, original_mult)
assert np.array_equal(mult, csr_mult)
assert np.array_equal(mult, csc_mult)

B = np.array([
    [2, 0, 0, -1],
    [0, 0, 0, 0],
    [0, 3, 0, 0]
])

y = np.array([4, 5, 7, 6])

B_csr = sp.csr_matrix(B)
B_csc = sp.csc_matrix(B)

assert np.array_equal(B_csr.toarray(), B)
assert np.array_equal(B_csc.toarray(), B)

assert np.array_equal(B @ y, matvec(B, y))
assert np.array_equal(B @ y, B_csr @ y)
assert np.array_equal(B @ y, B_csc @ y)

seed = 42
rng = np.random.default_rng(seed)

large_grid = rng.random((1000, 1000))
large_x = rng.random(1000)

mask = large_grid >= 0.05
large_grid[mask] = 0

large_grid = large_grid.astype(np.float32)
large_x = large_x.astype(np.float32)

nonzeros = np.count_nonzero(large_grid)

large_csr = sp.csr_matrix(large_grid)
large_csc = sp.csc_matrix(large_grid)

dense_result = large_grid @ large_x
csr_result = large_csr @ large_x
csc_result = large_csc @ large_x

assert dense_result.shape == (1000,)
assert csr_result.shape == (1000,)
assert csc_result.shape == (1000,)

grid64 = large_grid.astype(np.float64)
x64 = large_x.astype(np.float64)

reference = grid64 @ x64

dense_error = np.max(np.abs(dense_result.astype(np.float64) - reference))
csr_error = np.max(np.abs(csr_result.astype(np.float64) - reference))
csc_error = np.max(np.abs(csc_result.astype(np.float64) - reference))

print("Seed:", seed)
print("Matrix shape:", large_grid.shape)
print("Vector shape:", large_x.shape)
print("Nonzero elements:", nonzeros)
print("Dense error:", dense_error)
print("CSR error:", csr_error)
print("CSC error:", csc_error)
print("All tests passed")