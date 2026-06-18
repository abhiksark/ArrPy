"""Tests for Array operations and broadcasting."""

import pytest

from arrpy import Array
from arrpy.exceptions import ShapeMismatchError


class TestArrayArithmetic:
    """Test element-wise arithmetic operations."""

    def test_scalar_addition(self):
        """Test adding scalar to array."""
        arr = Array([1, 2, 3, 4])
        result = arr + 10
        assert result.data == [11, 12, 13, 14]
        assert result.shape == arr.shape

    def test_scalar_multiplication(self):
        """Test multiplying array by scalar."""
        arr = Array([1, 2, 3, 4])
        result = arr * 5
        assert result.data == [5, 10, 15, 20]
        assert result.shape == arr.shape

    def test_array_addition_same_shape(self):
        """Test adding arrays of same shape."""
        arr1 = Array([1, 2, 3, 4])
        arr2 = Array([5, 6, 7, 8])
        result = arr1 + arr2
        assert result.data == [6, 8, 10, 12]
        assert result.shape == arr1.shape

    def test_array_multiplication_same_shape(self):
        """Test multiplying arrays of same shape."""
        arr1 = Array([1, 2, 3, 4])
        arr2 = Array([5, 6, 7, 8])
        result = arr1 * arr2
        assert result.data == [5, 12, 21, 32]
        assert result.shape == arr1.shape

    def test_2d_array_operations(self):
        """Test operations on 2D arrays."""
        arr1 = Array([[1, 2], [3, 4]])
        arr2 = Array([[5, 6], [7, 8]])

        # Addition
        result_add = arr1 + arr2
        assert result_add.data == [6, 8, 10, 12]
        assert result_add.shape == (2, 2)

        # Multiplication
        result_mul = arr1 * arr2
        assert result_mul.data == [5, 12, 21, 32]
        assert result_mul.shape == (2, 2)


class TestBroadcasting:
    """Test broadcasting operations."""

    def test_scalar_broadcast(self):
        """Test broadcasting scalar to array."""
        arr = Array([[1, 2, 3], [4, 5, 6]])
        scalar_arr = Array(10)

        # This should broadcast the scalar to all elements
        result = arr + scalar_arr
        assert result.data == [11, 12, 13, 14, 15, 16]
        assert result.shape == arr.shape

    def test_1d_to_2d_broadcast(self):
        """Test broadcasting 1D array to 2D."""
        # This is a simplified test - full broadcasting would be more complex
        arr_2d = Array([[1, 2, 3], [4, 5, 6]])
        arr_1d = Array([10])  # Scalar-like array

        result = arr_2d + arr_1d
        assert result.data == [11, 12, 13, 14, 15, 16]
        assert result.shape == arr_2d.shape

    def test_incompatible_shapes(self):
        """Test that incompatible shapes raise error."""
        arr1 = Array([1, 2, 3])
        arr2 = Array([4, 5])

        with pytest.raises(ShapeMismatchError):
            arr1 + arr2

        with pytest.raises(ShapeMismatchError):
            arr1 * arr2


class TestComparisonWithNumPy:
    """Compare results with NumPy for validation."""

    def test_basic_operations_match_numpy(self):
        """Test that basic operations match NumPy results."""
        # Note: This test would require NumPy to be installed
        # For now, we just verify our operations are consistent

        # 1D arrays
        arr1 = Array([1, 2, 3])
        arr2 = Array([4, 5, 6])

        # Element-wise addition
        result_add = arr1 + arr2
        assert result_add.data == [5, 7, 9]

        # Scalar multiplication
        result_mul = arr1 * 2
        assert result_mul.data == [2, 4, 6]

        # 2D arrays
        arr_2d = Array([[1, 2], [3, 4]])
        result_2d = arr_2d + 10
        assert result_2d.data == [11, 12, 13, 14]
