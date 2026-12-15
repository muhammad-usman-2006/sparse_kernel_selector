import csv
def read_path(path):
    with open(path, "r") as f:
        grid = []
        expected_columns = None
        for i, line in enumerate(f, start=1):
            line = line.split()
            if not line:
                continue
            if expected_columns is None:
                expected_columns = len(line)
            elif len(line) != expected_columns:
                raise ValueError(f"Line {i}: Expected {expected_columns} columns, found {len(line)}")
            row = []
            for value in line:
                try:
                    row.append(int(value))
                except ValueError:
                    raise ValueError(f"Line {i}: '{value}' is not an integer")
            grid.append(row)
        if not grid:
            raise ValueError("File has no data")

        shape = (len(grid), len(grid[0]))
        return shape, read_matrix(grid)


def read_matrix(matrix):
    sparse = {}
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            if value != 0:
                sparse[(i, j)] = value
    return sparse

def get_value(sparse, row, column):
    return sparse.get((row, column), 0)

def write_summary(path):
    shape, sparse = read_path(path)
    rows = shape[0]
    columns = shape[1]
    nonzeros = len(sparse)

    density = nonzeros / (rows * columns)
    name = path.split("/")[-1]
    with open("results/tiny.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "rows", "columns", "nonzeros", "density"])
        writer.writerow([name, rows, columns, nonzeros, density])


if __name__ == "__main__":
    shape, sparse = read_path("tests/tiny.txt")
    assert get_value(sparse, 0, 1) == 0
    assert get_value(sparse, 0, 2) == -1
    assert (0, 1) not in sparse
    assert shape == (2, 3)
    assert sparse == {(0, 0): 2, (0, 2): -1, (1, 1): 3}
    assert len(sparse) == 3
    assert read_path("tests/blank_line.txt") == ((2, 3), {(0, 0): 2, (0, 2): -1, (1, 1): 3})

    try:
        read_path("tests/short_row.txt")
        assert False, "Expected ValueError for tests/short_row.txt"
    except ValueError as e:
        assert str(e) == "Line 3: Expected 3 columns, found 2"
    try:
        read_path("tests/word.txt")
        assert False, "Expected ValueError for tests/word.txt"
    except ValueError as e:
        assert str(e) == "Line 3: 'hello' is not an integer"

    assert read_path("tests/zero_row.txt") == ((3, 3), {(0, 0): 2, (0, 2): -1, (2, 1): 3})

    write_summary("tests/tiny.txt")
    with open("results/tiny.csv", "r", newline="") as f:
        reader = csv.reader(f)
        summary = list(reader)

    assert summary[0] == ["name", "rows", "columns", "nonzeros", "density"]
    assert summary[1] == ["tiny.txt", "2", "3", "3", "0.5"]
    assert len(summary) == 2

    print("All tests passed")