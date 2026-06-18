"""Demonstrate Array creation, indexing, and reshaping."""

from arrpy import Array


def main():
    print("ArrPy Indexing Demo")
    print("===================")

    # Array creation from nested lists
    print("\n1. Creating 2D array from nested lists:")
    arr_2d = Array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
    print(f"Array: {arr_2d}")
    print(f"Shape: {arr_2d.shape}")
    print(f"Number of dimensions: {arr_2d.ndim}")
    print(f"Total elements: {arr_2d.size}")

    # Basic indexing
    print("\n2. Basic indexing:")
    print(f"arr_2d[0, 0] = {arr_2d[0, 0]}")
    print(f"arr_2d[1, 2] = {arr_2d[1, 2]}")
    print(f"arr_2d[2, 3] = {arr_2d[2, 3]}")

    # Negative indexing
    print("\n3. Negative indexing:")
    print(f"arr_2d[-1, -1] = {arr_2d[-1, -1]}")  # Last element
    print(f"arr_2d[-3, -4] = {arr_2d[-3, -4]}")  # First element
    print(f"arr_2d[-2, -2] = {arr_2d[-2, -2]}")  # Middle element

    # Item assignment
    print("\n4. Item assignment:")
    print("Setting arr_2d[1, 1] = 100")
    arr_2d[1, 1] = 100
    print(f"New value: arr_2d[1, 1] = {arr_2d[1, 1]}")

    # 1D array operations
    print("\n5. 1D array operations:")
    arr_1d = Array([10, 20, 30, 40, 50])
    print(f"1D Array: {arr_1d}")
    print(f"First element: {arr_1d[0]}")
    print(f"Last element: {arr_1d[-1]}")

    # Creating array from flat data with shape
    print("\n6. Creating array from flat data with explicit shape:")
    flat_data = list(range(1, 13))
    arr_reshaped = Array(flat_data, shape=(3, 4))
    print(f"Flat data: {flat_data}")
    print(f"Reshaped to (3, 4): {arr_reshaped}")
    print(f"Element at (1, 2): {arr_reshaped[1, 2]}")

    # Demonstrating strides
    print("\n7. Understanding strides (row-major order):")
    print(f"Shape: {arr_reshaped.shape}")
    print(f"Strides: {arr_reshaped.strides}")
    print(
        "Strides indicate how many elements to skip to move one step in each dimension"
    )


if __name__ == "__main__":
    main()
