"""Benchmark ArrPy operations against NumPy."""

import timeit
from typing import Callable, List, Tuple

try:
    import numpy as np
    HAS_NUMPY = True
except ImportError:
    HAS_NUMPY = False
    print("NumPy not installed. Benchmarks will only show ArrPy timings.")

from arrpy import Array


def benchmark_function(func: Callable, name: str, number: int = 1000) -> float:
    """Benchmark a function and return execution time.
    
    Args:
        func: Function to benchmark
        name: Name of the benchmark
        number: Number of iterations
        
    Returns:
        Average execution time per iteration
    """
    time_taken = timeit.timeit(func, number=number)
    avg_time = time_taken / number
    return avg_time


def format_time(seconds: float) -> str:
    """Format time in appropriate units."""
    if seconds < 1e-6:
        return f"{seconds * 1e9:.2f} ns"
    elif seconds < 1e-3:
        return f"{seconds * 1e6:.2f} µs"
    elif seconds < 1:
        return f"{seconds * 1e3:.2f} ms"
    else:
        return f"{seconds:.2f} s"


def benchmark_vector_addition():
    """Benchmark vector addition."""
    print("\nVector Addition Benchmark")
    print("-" * 50)
    
    sizes = [10, 100, 1000]
    
    for size in sizes:
        print(f"\nVector size: {size}")
        
        # ArrPy benchmark
        data1 = list(range(size))
        data2 = list(range(size, size * 2))
        
        def arrpy_add():
            arr1 = Array(data1)
            arr2 = Array(data2)
            result = arr1 + arr2
            return result
        
        arrpy_time = benchmark_function(arrpy_add, f"ArrPy add {size}")
        print(f"  ArrPy:  {format_time(arrpy_time)}")
        
        # NumPy benchmark
        if HAS_NUMPY:
            np_data1 = np.array(data1)
            np_data2 = np.array(data2)
            
            def numpy_add():
                result = np_data1 + np_data2
                return result
            
            numpy_time = benchmark_function(numpy_add, f"NumPy add {size}")
            print(f"  NumPy:  {format_time(numpy_time)}")
            print(f"  Ratio:  {arrpy_time / numpy_time:.2f}x slower")


def benchmark_scalar_multiplication():
    """Benchmark scalar multiplication."""
    print("\nScalar Multiplication Benchmark")
    print("-" * 50)
    
    sizes = [10, 100, 1000]
    scalar = 3.14
    
    for size in sizes:
        print(f"\nVector size: {size}")
        
        # ArrPy benchmark
        data = list(range(size))
        
        def arrpy_mul():
            arr = Array(data)
            result = arr * scalar
            return result
        
        arrpy_time = benchmark_function(arrpy_mul, f"ArrPy mul {size}")
        print(f"  ArrPy:  {format_time(arrpy_time)}")
        
        # NumPy benchmark
        if HAS_NUMPY:
            np_data = np.array(data)
            
            def numpy_mul():
                result = np_data * scalar
                return result
            
            numpy_time = benchmark_function(numpy_mul, f"NumPy mul {size}")
            print(f"  NumPy:  {format_time(numpy_time)}")
            print(f"  Ratio:  {arrpy_time / numpy_time:.2f}x slower")


def benchmark_2d_operations():
    """Benchmark 2D array operations."""
    print("\n2D Array Operations Benchmark")
    print("-" * 50)
    
    shapes = [(10, 10), (50, 50), (100, 100)]
    
    for shape in shapes:
        print(f"\nArray shape: {shape}")
        size = shape[0] * shape[1]
        
        # ArrPy benchmark
        data1 = list(range(size))
        data2 = list(range(size, size * 2))
        
        def arrpy_2d():
            arr1 = Array(data1, shape=shape)
            arr2 = Array(data2, shape=shape)
            result = arr1 + arr2
            return result
        
        arrpy_time = benchmark_function(arrpy_2d, f"ArrPy 2D {shape}", number=100)
        print(f"  ArrPy:  {format_time(arrpy_time)}")
        
        # NumPy benchmark
        if HAS_NUMPY:
            np_data1 = np.array(data1).reshape(shape)
            np_data2 = np.array(data2).reshape(shape)
            
            def numpy_2d():
                result = np_data1 + np_data2
                return result
            
            numpy_time = benchmark_function(numpy_2d, f"NumPy 2D {shape}", number=100)
            print(f"  NumPy:  {format_time(numpy_time)}")
            print(f"  Ratio:  {arrpy_time / numpy_time:.2f}x slower")


def benchmark_array_creation():
    """Benchmark array creation."""
    print("\nArray Creation Benchmark")
    print("-" * 50)
    
    sizes = [10, 100, 1000]
    
    for size in sizes:
        print(f"\nArray size: {size}")
        
        # ArrPy benchmark
        data = list(range(size))
        
        def arrpy_create():
            arr = Array(data)
            return arr
        
        arrpy_time = benchmark_function(arrpy_create, f"ArrPy create {size}")
        print(f"  ArrPy:  {format_time(arrpy_time)}")
        
        # NumPy benchmark
        if HAS_NUMPY:
            def numpy_create():
                arr = np.array(data)
                return arr
            
            numpy_time = benchmark_function(numpy_create, f"NumPy create {size}")
            print(f"  NumPy:  {format_time(numpy_time)}")
            print(f"  Ratio:  {arrpy_time / numpy_time:.2f}x slower")


def main():
    """Run all benchmarks."""
    print("=" * 60)
    print("ArrPy Performance Benchmarks")
    print("=" * 60)
    
    if HAS_NUMPY:
        print("\nComparing ArrPy with NumPy")
    else:
        print("\nRunning ArrPy benchmarks only (NumPy not installed)")
    
    benchmark_array_creation()
    benchmark_vector_addition()
    benchmark_scalar_multiplication()
    benchmark_2d_operations()
    
    print("\n" + "=" * 60)
    print("Benchmark complete!")
    print("=" * 60)
    
    if HAS_NUMPY:
        print("\nNote: ArrPy is a pure-Python implementation for educational purposes.")
        print("NumPy uses optimized C code, so performance differences are expected.")


if __name__ == "__main__":
    main()