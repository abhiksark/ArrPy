"""Tests for Array class basic functionality."""

from arrpy import Array


class TestArrayInitialization:
    """Test Array construction from various inputs."""

    def test_1d_list_initialization(self):
        """Test creating 1D array from list."""
        arr = Array([1, 2, 3, 4, 5])
        assert arr.shape == (5,)
        assert arr.data == [1, 2, 3, 4, 5]
        assert arr.ndim == 1
        assert arr.size == 5

    def test_2d_nested_list_initialization(self):
        """Test creating 2D array from nested lists."""
        arr = Array([[1, 2, 3], [4, 5, 6]])
        assert arr.shape == (2, 3)
        assert arr.data == [1, 2, 3, 4, 5, 6]
        assert arr.ndim == 2
        assert arr.size == 6

    def test_flat_data_with_shape(self):
        """Test creating array from flat data with explicit shape."""
        arr = Array([1, 2, 3, 4, 5, 6], shape=(2, 3))
        assert arr.shape == (2, 3)
        assert arr.data == [1, 2, 3, 4, 5, 6]
        assert arr.ndim == 2
        assert arr.size == 6

    def test_scalar_initialization(self):
        """Test creating 0D array from scalar."""
        arr = Array(42)
        assert arr.shape == ()
        assert arr.data == [42]
        assert arr.ndim == 0
        assert arr.size == 1


class TestArrayIndexing:
    """Test Array indexing and item access."""

    def test_1d_indexing(self):
        """Test indexing 1D arrays."""
        arr = Array([10, 20, 30, 40, 50])
        assert arr[0] == 10
        assert arr[2] == 30
        assert arr[4] == 50

    def test_1d_negative_indexing(self):
        """Test negative indexing for 1D arrays."""
        arr = Array([10, 20, 30, 40, 50])
        assert arr[-1] == 50
        assert arr[-2] == 40
        assert arr[-5] == 10

    def test_2d_indexing(self):
        """Test indexing 2D arrays."""
        arr = Array([[1, 2, 3], [4, 5, 6]])
        assert arr[0, 0] == 1
        assert arr[0, 2] == 3
        assert arr[1, 1] == 5
        assert arr[1, 2] == 6

    def test_2d_negative_indexing(self):
        """Test negative indexing for 2D arrays."""
        arr = Array([[1, 2, 3], [4, 5, 6]])
        assert arr[-1, -1] == 6
        assert arr[-2, -3] == 1
        assert arr[-1, 0] == 4


class TestArrayAssignment:
    """Test Array item assignment."""

    def test_1d_assignment(self):
        """Test assignment in 1D arrays."""
        arr = Array([1, 2, 3, 4, 5])
        arr[0] = 10
        assert arr[0] == 10
        arr[-1] = 50
        assert arr[-1] == 50

    def test_2d_assignment(self):
        """Test assignment in 2D arrays."""
        arr = Array([[1, 2, 3], [4, 5, 6]])
        arr[0, 0] = 10
        assert arr[0, 0] == 10
        arr[1, 2] = 60
        assert arr[1, 2] == 60
        arr[-1, -1] = 99
        assert arr[-1, -1] == 99


class TestArrayStrides:
    """Test stride computation."""

    def test_1d_strides(self):
        """Test strides for 1D array."""
        arr = Array([1, 2, 3, 4, 5])
        assert arr.strides == (1,)

    def test_2d_strides(self):
        """Test strides for 2D array (row-major)."""
        arr = Array([[1, 2, 3], [4, 5, 6]])
        assert arr.strides == (3, 1)

    def test_3d_strides(self):
        """Test strides for 3D array (row-major)."""
        arr = Array([1, 2, 3, 4, 5, 6, 7, 8], shape=(2, 2, 2))
        assert arr.strides == (4, 2, 1)
