"""Demonstrate Array arithmetic operations and broadcasting."""

from arrpy import Array
from arrpy.exceptions import ShapeMismatchError


def main():
    print("ArrPy Operations Demo")
    print("====================")

    # Basic arithmetic operations
    print("\n1. Element-wise operations on 1D arrays:")
    arr1 = Array([1, 2, 3])
    arr2 = Array([4, 5, 6])

    print(f"arr1 = {arr1}")
    print(f"arr2 = {arr2}")
    print(f"arr1 + arr2 = {arr1 + arr2}")
    print(f"arr1 * arr2 = {arr1 * arr2}")

    # Scalar operations
    print("\n2. Scalar operations:")
    arr = Array([1, 2, 3, 4, 5])
    print(f"arr = {arr}")
    print(f"arr + 10 = {arr + 10}")
    print(f"arr * 3 = {arr * 3}")

    # 2D array operations
    print("\n3. Operations on 2D arrays:")
    mat1 = Array([[1, 2], [3, 4]])
    mat2 = Array([[5, 6], [7, 8]])

    print(f"mat1 = {mat1}")
    print(f"mat2 = {mat2}")
    print(f"mat1 + mat2 = {mat1 + mat2}")
    print(f"mat1 * mat2 = {mat1 * mat2}")

    # Broadcasting examples
    print("\n4. Broadcasting examples:")

    # Broadcasting scalar-like array
    print("\n4a. Broadcasting scalar array to 2D array:")
    arr_2d = Array([[1, 2, 3], [4, 5, 6]])
    scalar_arr = Array([10])  # Scalar-like array

    print(f"2D array: {arr_2d}")
    print(f"Scalar array: {scalar_arr}")
    print(f"Result: {arr_2d + scalar_arr}")

    # Different ways to create arrays
    print("\n5. Different ways to create arrays:")

    # From nested lists
    nested_arr = Array([[1, 2, 3], [4, 5, 6]])
    print(f"From nested lists: {nested_arr}")

    # From flat data with shape
    flat_arr = Array([1, 2, 3, 4, 5, 6], shape=(2, 3))
    print(f"From flat data with shape (2, 3): {flat_arr}")

    # Operations between them
    print(f"Are they equal for operations? {(nested_arr + flat_arr).data}")

    # Error handling
    print("\n6. Shape mismatch handling:")
    try:
        arr_a = Array([1, 2, 3])
        arr_b = Array([4, 5])
        result = arr_a + arr_b
    except ShapeMismatchError as e:
        print(f"Error caught: {e}")

    # Complex expression
    print("\n7. Complex expressions:")
    a = Array([1, 2, 3])
    b = Array([4, 5, 6])
    c = Array([7, 8, 9])

    result = a + b * 2 + c
    print(f"a = {a}")
    print(f"b = {b}")
    print(f"c = {c}")
    print(f"a + b * 2 + c = {result}")


if __name__ == "__main__":
    main()
