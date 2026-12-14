import csv
def read_file(file):
    with open(file, "r") as f:
        new_list = []
        expected_columns = None
        for i, line in enumerate(f, start=1):
            line = line.split()
            if line == []:
                continue
            if expected_columns is None:
                expected_columns = len(line)
            elif len(line) != expected_columns:
                raise ValueError(f"Line {i}: Expected {expected_columns} columns, found {len(line)}")

            newer_list = []
            for char in line:
                try:
                    newer_list.append(int(char))
                except ValueError:
                    raise ValueError(f"Line {i}: '{char}' is not an integer")
            new_list.append(newer_list)

        if not new_list:
            raise ValueError("File has no data")

        shape = (len(new_list), len(new_list[0]))
        return shape, read_matrix(new_list)

    
def read_matrix(matrix):
    sparse = {}

    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            if value != 0:
                sparse[(i, j)] = value

    return sparse


def get_value(sparse, row, column):
    return sparse.get((row, column), 0)

grid = [
    [0, 5, 0],
    [0, 0, 8]
]

matrix = read_matrix(grid)

row = set()
for key in matrix:
    row.add(key[0])

total_entries = len(matrix)
shape = (len(grid), len(grid[0]))

print(row)
print(total_entries)
print(shape)

new_matrix = matrix.copy()

for key in matrix:
    if key[0] == 1:
        del new_matrix[key]

new_row = set()
for key in new_matrix:
    new_row.add(key[0])
new_total_entries = len(new_matrix)

print(new_row)
print(new_total_entries)
print(shape)

print(read_file("tests/tiny.txt"))

def write_summary(file):
    shape, sparse = read_file(file)

    rows = shape[0]
    columns = shape[1]
    nonzeros = len(sparse)

    density = nonzeros / (rows * columns)

    with open("results/tiny.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "rows", "columns", "nonzeros", "density"])
        writer.writerow([file, rows, columns, nonzeros, density])
write_summary("tests/tiny.txt")
with open("results/tiny.csv", "r", newline="") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)