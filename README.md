# Sparse Kernel Selector

In my project, I am exploring whether machine learning can
predict the fastest CPU-based matrix multiplication kernel
from the properties of a matrix.

Sparse representations can reduce unnecessary arithmetic
operations but introduce additional memory accesses and format conversion
costs.

I want to see whether the time saved by reducing the number
of arithmetic operations is enough to justify these additional
costs and whether this can be predicted beforehand.

## Research Questions

- How do matrix dimensions, sparsity and the distribution
  of nonzero values affect kernel performance?

- Can a learned kernel selector outperform a simple
  density-based selection rule after accounting for
  feature extraction, prediction and conversion costs?

- How many repeated multiplications are required to
  justify switching to a sparse representation?

- Can a selector trained on scientific matrices
  generalize to pruned neural network weights?

## Planned Experiments

- Benchmark dense, blocked dense, CSR and CSC
  implementations on CPU.

- Evaluate kernel selection using matrices from the
  [SuiteSparse Matrix Collection](https://sparse.tamu.edu/).

- Measure end-to-end execution costs across different
  batch sizes and matrix reuse counts.

- Compare the performance of the learned selector
  with a simple density-based selection rule.

- Evaluate generalization to neural network weight
  matrices under different pruning strategies.

## Status

So far, I have written functions to read a matrix from
a text file and identify the nonzero values in it.

These values are stored in a dictionary called sparse,
where each key is a tuple representing the position of
a nonzero value in the original matrix and the value
associated with that key is the actual number at that
position.

I have stored the shape of the original matrix separately
since there is no way of knowing its exact dimensions
from the dictionary alone.

I have also written a function to calculate the density
of the matrix and save it to a CSV file along with the
name of the input file, the number of rows and columns
and the number of nonzero values.

The program checks whether all rows have the same number
of columns and whether all the values are integers.
If either of these conditions is not met, it reports
the line number and the reason for the error.

I have written tests to make sure that the nonzero values
are stored at the correct positions and that the program
can distinguish between a blank line and a row containing
only zeros.

## How to Run

The program requires Python 3.6 or later.

From the project folder, run the following commands:

```bash
mkdir -p results
python3 src/read_matrix.py
```

The program reads the matrix from `tests/tiny.txt`
and writes the results to `results/tiny.csv`.

The CSV file is created automatically and overwritten
each time the program runs.

The tests are included in `read_matrix.py` and run
alongside the program.

## Example

### Input

The input is a text file containing a matrix of integers.
Each row is written on a separate line with spaces
between the values.

`tests/tiny.txt`

```text
2 0 -1
0 3 0
```

### Output

The reader returns the shape of the original matrix
and a dictionary containing its nonzero values.

```python
((2, 3), {(0, 0): 2, (0, 2): -1, (1, 1): 3})
```

Since three out of the six values in the matrix are
nonzero, the density of the matrix is 0.5.

The following is written to `results/tiny.csv`:

```csv
name,rows,columns,nonzeros,density
tiny.txt,2,3,3,0.5
```

## Numerical Accuracy

I compared dense, CSR and CSC matrix-vector multiplication using
a randomly generated sparse matrix.

- Random seed: 42
- Matrix dimensions: 1000 x 1000
- Nonzero elements: 49,794
- Sparsity: 95.02%
- Input precision: float32
- Reference precision: float64

| Method | Maximum absolute error |
|--------|------------------------|
| Dense  | 9.10e-08               |
| CSR    | 2.53e-07               |
| CSC    | 2.53e-07               |

Dense multiplication produced the smallest rounding error in
this experiment. All three methods produced very similar results.