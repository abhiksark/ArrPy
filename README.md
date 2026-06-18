# ArrPy

A pure-Python NumPy-like array library for educational and lightweight applications.

## Version

This is ArrPy v0.1.0 - a minimal implementation focusing on core array functionality.

## Features

- N-dimensional array support with row-major (C-style) memory layout
- Integer indexing with negative-index support
- Slicing along axis 0 (e.g. `arr[a:b:s]`), returning copies
- Element-wise arithmetic operations (+, -, *, /)
- Element-wise comparisons (==, !=, <, <=, >, >=) and unary -, +, abs()
- Broadcasting support for compatible shapes
- Iteration along axis 0, len(), and NumPy-style truthiness
- Pure Python implementation with no external dependencies

## Installation

```bash
# Clone the repository
git clone https://github.com/arrpy/arrpy.git
cd arrpy

# Install in development mode
make install
# or
pip install -e .
```

## Usage

### Creating Arrays

```python
from arrpy import Array

# From nested lists
arr1 = Array([[1, 2, 3], [4, 5, 6]])

# From flat data with shape
arr2 = Array([1, 2, 3, 4, 5, 6], shape=(2, 3))

# 1D array
arr3 = Array([1, 2, 3, 4, 5])
```

### Indexing and Slicing

```python
# Get element
value = arr1[0, 1]  # Returns 2

# Set element
arr1[1, 2] = 10

# Negative indexing
corner = arr1[-1, -1]  # Last element

# Row of a 2-D array (sub-array along axis 0)
row = arr1[0]         # Array([1, 2, 3], shape=(3,))

# Slice along axis 0 (returns a copy)
top = arr1[0:1]       # first row as a (1, 3) array
rev = Array([1, 2, 3])[::-1]  # Array([3, 2, 1], shape=(3,))
```

### Arithmetic Operations

```python
# Element-wise addition
result = arr1 + arr2

# Element-wise multiplication
result = arr1 * 2

# Broadcasting
arr_1d = Array([1, 2, 3])
arr_2d = Array([[1], [2]])
result = arr_2d + arr_1d  # Broadcasting (2, 1) + (3,) -> (2, 3)
```

## Development

### Running Tests

```bash
make test
# or
pytest --strict-markers
```

### Running Benchmarks

```bash
make benchmark
# or
python -m benchmarks.benchmark
```

### Linting and Formatting

```bash
# Run linter
make lint

# Format code
make format
```

## Project Structure

```
arrpy/
├── src/
│   └── arrpy/
│       ├── __init__.py
│       ├── array.py      # Core Array class
│       ├── utils.py      # Utility functions
│       └── exceptions.py # Custom exceptions
├── tests/
│   ├── test_array.py     # Array functionality tests
│   └── test_ops.py       # Operations tests
├── examples/
│   ├── demo_indexing.py  # Indexing examples
│   └── demo_operations.py # Operations examples
└── benchmarks/
    └── benchmark.py      # Performance benchmarks
```

## License

MIT License - see LICENSE file for details.