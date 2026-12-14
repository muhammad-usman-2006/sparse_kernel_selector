# Sparse Kernel Selector

In this project, I am exploring whether machine learning can predict
the fastest CPU-based matrix multiplication kernel from
the properties of a matrix.

Sparse representations can reduce unnecessary arithmetic
operations but introduce additional memory accesses and format 
conversion costs. I want to investigate when the benefits 
of using it outweigh these costs and whether 
this can be predicted before
performing the multiplication.

## Research Questions

- How do matrix dimensions, sparsity, and the distribution
  of nonzero values affect kernel performance?

- Can a learned kernel selector outperform a simple
  density-based selection rule after accounting for
  feature extraction, prediction, and conversion costs?

- How many repeated multiplications are required to
  justify switching to a sparse representation?

- Can a selector trained on scientific matrices
  generalize to pruned neural network weights?

## Planned Experiments

- Benchmark dense, blocked dense, compressed sparse row
  (CSR), and compressed sparse column (CSC) implementations
  on CPU.

- Evaluate kernel selection using matrices from the
  [SuiteSparse Matrix Collection](https://sparse.tamu.edu/).

- Measure total execution time across different batch sizes
  and matrix reuse counts.

- Compare the performance of the learned selector with
  a simple density-based selection rule.

- Evaluate how well the selector generalizes to neural
  network weight matrices under different pruning strategies.

## Status

So far, I have written functions to read a matrix from a
text file and store its nonzero values in a dictionary.
Each key represents the position of a nonzero value in
the original matrix and the corresponding value is the
number at that position.

I store the dimensions of the original matrix separately
because the dictionary alone cannot give info whether there
are additional rows or columns containing only zeros.

I have also written a function to calculate the density
of a matrix and save it to a CSV file along with the
filename, number of rows, columns, and nonzero values.

The program checks for inconsistent row lengths and invalid
integers and reports the line number and reason for the
error.

I have written tests to check that the matrix is read
correctly, that blank lines and rows of zeros are handled
properly and that invalid inputs raise the expected errors.

## How to Run

The program requires Python 3.6 or later.

From the project folder, run:

```bash
mkdir -p results
python3 src/read_matrix.py
```

The program reads the matrix from `tests/tiny.txt` and
saves the results to `results/tiny.csv`. The CSV file is
created automatically and overwritten each time the
program runs.

The tests are included in `read_matrix.py` and run
alongside the program.

## Example

### Input

The input is a text file containing a matrix of integers,
with each row on a separate line and values separated
by spaces.

`tests/tiny.txt`

```text
2 0 -1
0 3 0
```

### Output

The reader returns the dimensions of the original matrix
and a dictionary containing its nonzero values, with row
and column indices starting from zero.

```python
((2, 3), {(0, 0): 2, (0, 2): -1, (1, 1): 3})
```

The matrix contains three nonzero values out of six
elements, giving it a density of 0.5.

`results/tiny.csv`

```csv
name,rows,columns,nonzeros,density
tests/tiny.txt,2,3,3,0.5
```