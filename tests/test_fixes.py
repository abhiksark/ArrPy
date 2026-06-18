# tests/test_fixes.py
"""Regression tests for construction, indexing, and broadcasting bug fixes."""

import pytest

from arrpy import Array
from arrpy.exceptions import ShapeMismatchError


def test_jagged_nested_list_rejected():
    with pytest.raises(ValueError):
        Array([[1, 2], [3]])


def test_flat_data_length_must_match_shape():
    with pytest.raises(ValueError):
        Array([1, 2, 3], shape=(2, 3))


def test_out_of_bounds_index_raises():
    arr = Array([[1, 2, 3], [4, 5, 6]])
    with pytest.raises(IndexError):
        arr[0, 5]
    with pytest.raises(IndexError):
        arr[2, 0]


def test_3d_nested_list_inference():
    arr = Array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
    assert arr.shape == (2, 2, 2)
    assert arr.size == 8
    assert arr.strides == (4, 2, 1)
    assert arr[1, 0, 1] == 6


def test_reflected_operators():
    arr = Array([1, 2, 3])
    assert (10 + arr).data == [11, 12, 13]
    assert (2 * arr).data == [2, 4, 6]


def test_row_vector_broadcast():
    mat = Array([[1, 2, 3], [4, 5, 6]])
    vec = Array([10, 20, 30])
    result = mat + vec
    assert result.shape == (2, 3)
    assert result.data == [11, 22, 33, 14, 25, 36]


def test_column_vector_broadcast():
    mat = Array([[1, 2, 3], [4, 5, 6]])
    col = Array([10, 20], shape=(2, 1))
    result = mat + col
    assert result.shape == (2, 3)
    assert result.data == [11, 12, 13, 24, 25, 26]


def test_truly_incompatible_shapes_raise():
    with pytest.raises(ShapeMismatchError):
        Array([1, 2, 3]) + Array([1, 2])


def test_subtraction():
    assert (Array([5, 7, 9]) - Array([1, 2, 3])).data == [4, 5, 6]
    assert (Array([5, 7, 9]) - 1).data == [4, 6, 8]
    assert (10 - Array([1, 2, 3])).data == [9, 8, 7]


def test_division():
    assert (Array([6, 8, 10]) / 2).data == [3, 4, 5]
    assert (Array([6, 8, 12]) / Array([2, 4, 6])).data == [3, 2, 2]
    assert (12 / Array([2, 4, 6])).data == [6, 3, 2]


def test_copy_construction():
    src = Array([[1, 2], [3, 4]])
    copy = Array(src)
    assert copy.shape == (2, 2)
    assert copy.data == [1, 2, 3, 4]
    # The copy must be independent, not aliased to the source.
    copy[0, 0] = 99
    assert src[0, 0] == 1


def test_tuple_input():
    assert Array((1, 2, 3)).shape == (3,)
    nested = Array([(1, 2), (3, 4)])
    assert nested.shape == (2, 2)
    assert nested.data == [1, 2, 3, 4]


def test_len():
    assert len(Array([1, 2, 3])) == 3
    assert len(Array([[1, 2, 3], [4, 5, 6]])) == 2  # axis 0
    with pytest.raises(TypeError):
        len(Array(5))  # 0-d has no length


def test_bool():
    assert bool(Array([5])) is True
    assert bool(Array([0])) is False
    assert bool(Array([])) is False
    with pytest.raises(ValueError):
        bool(Array([1, 2, 3]))  # ambiguous for > 1 element


def test_comparisons_elementwise():
    a = Array([1, 2, 3])
    b = Array([3, 2, 1])
    assert (a == b).data == [False, True, False]
    assert (a != b).data == [True, False, True]
    assert (a < b).data == [True, False, False]
    assert (a >= b).data == [False, True, True]
    assert (Array([[1, 2], [3, 4]]) > 2).data == [False, False, True, True]


def test_unary_ops():
    assert (-Array([1, -2, 3])).data == [-1, 2, -3]
    assert abs(Array([-1, -2, 3])).data == [1, 2, 3]
    assert (+Array([1, -2])).data == [1, -2]


def test_array_is_unhashable():
    with pytest.raises(TypeError):
        hash(Array([1, 2, 3]))


def test_partial_indexing_returns_row():
    a = Array([[1, 2, 3], [4, 5, 6]])
    assert a[0].shape == (3,)
    assert a[0].data == [1, 2, 3]
    assert a[-1].data == [4, 5, 6]
    # 3-D: arr[i] returns a 2-D sub-array.
    b = Array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
    assert b[1].shape == (2, 2)
    assert b[1].data == [5, 6, 7, 8]
    with pytest.raises(IndexError):
        a[5]


def test_slicing_axis0():
    a = Array([10, 20, 30, 40, 50])
    assert a[1:4].data == [20, 30, 40]
    assert a[1:4].shape == (3,)
    assert a[::2].data == [10, 30, 50]
    assert a[::-1].data == [50, 40, 30, 20, 10]
    assert a[5:5].data == []  # empty slice
    # 2-D slice keeps axis 0.
    m = Array([[1, 2], [3, 4], [5, 6]])
    assert m[0:2].shape == (2, 2)
    assert m[0:2].data == [1, 2, 3, 4]
    assert m[1:].data == [3, 4, 5, 6]


def test_slicing_returns_copies():
    a = Array([1, 2, 3, 4])
    s = a[1:3]
    s[0] = 99
    assert a.data == [1, 2, 3, 4]  # original untouched


def test_unsupported_slice_paths_raise_clearly():
    a = Array([[1, 2, 3], [4, 5, 6]])
    with pytest.raises(NotImplementedError):
        a[:, 0]
    with pytest.raises(NotImplementedError):
        a[0, 1:3]
    with pytest.raises(NotImplementedError):
        a[0:1] = 5


def test_iteration_yields_rows_not_empty():
    # 1-D iterates scalar elements.
    assert list(Array([1, 2, 3])) == [1, 2, 3]
    # 2-D must iterate rows, not silently yield nothing.
    rows = list(Array([[1, 2], [3, 4]]))
    assert [r.data for r in rows] == [[1, 2], [3, 4]]
    assert [r.shape for r in rows] == [(2,), (2,)]
    # 3-D yields 2-D sub-arrays.
    subs = list(Array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]]))
    assert len(subs) == 2
    assert subs[0].shape == (2, 2)
    assert subs[1].data == [5, 6, 7, 8]
    # 0-d is not iterable.
    with pytest.raises(TypeError):
        list(Array(5))


def test_iterable_input():
    assert Array(range(3)).shape == (3,)
    assert Array(range(3)).data == [0, 1, 2]
    # Strings are 0-d scalars, not sequences of characters (NumPy-consistent).
    s = Array("abc")
    assert s.shape == ()
    assert s.data == ["abc"]


def test_unsupported_operand_raises_typeerror():
    # Non-Array, non-scalar operands must raise TypeError, not AttributeError.
    for bad in ([4, 5, 6], "x", 2j):
        with pytest.raises(TypeError):
            Array([1, 2, 3]) + bad
    with pytest.raises(TypeError):
        [4, 5, 6] + Array([1, 2, 3])
    with pytest.raises(TypeError):
        Array([1, 2, 3]) * "x"


def test_readme_broadcasting_example():
    # (2, 1) + (3,) -> (2, 3); previously raised, now broadcasts.
    result = Array([[1], [2]]) + Array([1, 2, 3])
    assert result.shape == (2, 3)
    assert result.data == [2, 3, 4, 3, 4, 5]
