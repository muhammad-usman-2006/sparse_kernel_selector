# Sparse Kernel Selector

A project exploring whether machine learning can
predict the fastest CPU-based matrix multiplication kernel
from the properties of a matrix.

Sparse representations can reduce unnecessary arithmetic
operations, but introduce additional memory accesses,
indexing overhead, and format conversion costs.

## Research Questions

- How do matrix dimensions, sparsity, and nonzero
  distribution affect kernel performance?

- Can a learned kernel selector outperform a simple
  density-based selection rule after accounting for
  feature extraction, prediction, and conversion costs?

- How many repeated multiplications are required to
  justify switching to a sparse representation?

- Can a selector trained on scientific matrices
  generalize to pruned neural network weights?

## Planned Experiments

- Benchmark dense, blocked dense, CSR, and CSC
  implementations on CPU.

- Evaluate kernel selection using matrices from the
  SuiteSparse Matrix Collection.

- Measure end-to-end execution costs across different
  batch sizes and matrix reuse counts.

- Evaluate generalization to neural network weight
  matrices under different pruning strategies.

## Status

Early Stage.