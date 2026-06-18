# src/arrpy/utils.py
"""Utility functions for array operations."""

from math import prod
from typing import TYPE_CHECKING, List, Tuple

from .exceptions import ShapeMismatchError

if TYPE_CHECKING:
    from .array import Array


def broadcast_flat(a: "Array", b: "Array") -> Tuple[List, List, Tuple[int, ...]]:
    """Broadcast two arrays and return flattened data with result shape.

    Implements NumPy-style broadcasting: shapes are aligned from the trailing
    dimension; a dimension is compatible when the sizes are equal or one is 1.

    Args:
        a: First array
        b: Second array

    Returns:
        Tuple of (flat_a, flat_b, result_shape) after broadcasting

    Raises:
        ShapeMismatchError: If shapes cannot be broadcast together
    """
    result_shape, padded_a, padded_b = _broadcast_shapes(a.shape, b.shape)
    flat_a = _expand(a.data, padded_a, result_shape)
    flat_b = _expand(b.data, padded_b, result_shape)
    return flat_a, flat_b, result_shape


def _broadcast_shapes(
    shape_a: Tuple[int, ...], shape_b: Tuple[int, ...]
) -> Tuple[Tuple[int, ...], Tuple[int, ...], Tuple[int, ...]]:
    """Return (result_shape, left_padded_a, left_padded_b)."""
    ndim = max(len(shape_a), len(shape_b))
    padded_a = (1,) * (ndim - len(shape_a)) + tuple(shape_a)
    padded_b = (1,) * (ndim - len(shape_b)) + tuple(shape_b)

    result = []
    for dim_a, dim_b in zip(padded_a, padded_b):
        if dim_a == dim_b or dim_a == 1 or dim_b == 1:
            result.append(max(dim_a, dim_b))
        else:
            raise ShapeMismatchError(
                f"Cannot broadcast shapes {tuple(shape_a)} and {tuple(shape_b)}"
            )
    return tuple(result), padded_a, padded_b


def _expand(
    data: List, padded_shape: Tuple[int, ...], target_shape: Tuple[int, ...]
) -> List:
    """Repeat flat ``data`` (laid out as ``padded_shape``) up to ``target_shape``.

    A broadcast axis (size 1 in the source) gets stride 0, so its single value
    is reused along that axis.
    """
    ndim = len(target_shape)
    strides = [0] * ndim
    stride = 1
    for axis in range(ndim - 1, -1, -1):
        if padded_shape[axis] != 1:
            strides[axis] = stride
            stride *= padded_shape[axis]

    result = []
    index = [0] * ndim
    for _ in range(prod(target_shape)):
        result.append(data[sum(index[d] * strides[d] for d in range(ndim))])
        for axis in range(ndim - 1, -1, -1):
            index[axis] += 1
            if index[axis] < target_shape[axis]:
                break
            index[axis] = 0
    return result
