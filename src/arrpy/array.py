# src/arrpy/array.py
"""Core Array class implementation."""

import operator
from math import prod
from typing import Any, List, Optional, Tuple, Union

from .utils import broadcast_flat


class Array:
    """N-dimensional array class with row-major (C-style) memory layout."""

    def __init__(
        self, data: Union[List, "Array"], shape: Optional[Tuple[int, ...]] = None
    ):
        """Initialize an Array from nested lists or flat data with shape.

        Args:
            data: Input data as nested lists/tuples, a flat sequence, or an Array
            shape: Optional shape tuple. If provided, data must be flat.
        """
        if isinstance(data, Array):
            # Copy-construction: reuse the source's flat data (and shape).
            if shape is None:
                shape = data.shape
            data = list(data.data)

        if shape is not None:
            # Initialize from flat data with explicit shape
            self.data = list(data)
            expected = prod(shape)
            if len(self.data) != expected:
                raise ValueError(
                    f"shape {tuple(shape)} requires {expected} elements, "
                    f"got {len(self.data)}"
                )
            self.shape = tuple(shape)
        else:
            # Initialize from nested lists
            self.data, self.shape = self._flatten_and_infer(data)

        self.ndim = len(self.shape)
        self.size = len(self.data)
        self.strides = self._compute_strides()

    def _compute_strides(self) -> Tuple[int, ...]:
        """Compute strides for row-major (C-style) memory layout.

        Returns:
            Tuple of strides for each dimension
        """
        # Placeholder implementation
        strides = []
        stride = 1
        for dim in reversed(self.shape):
            strides.append(stride)
            stride *= dim
        return tuple(reversed(strides))

    def _flatten_and_infer(self, data: List) -> Tuple[List, Tuple[int, ...]]:
        """Flatten nested lists and infer shape.

        Args:
            data: Nested list/tuple structure

        Returns:
            Tuple of (flat_data, shape)

        Raises:
            ValueError: If nested sequences are jagged (inconsistent sub-shapes).
        """
        # Strings/bytes and non-iterables are scalars (0-d), matching NumPy.
        if isinstance(data, (str, bytes)) or not hasattr(data, "__iter__"):
            return [data], ()
        if not isinstance(data, (list, tuple)):
            # Materialize ranges, generators, and other iterables.
            data = list(data)
        if not data:
            return [], (0,)

        flat: List = []
        sub_shape: Optional[Tuple[int, ...]] = None
        for item in data:
            item_flat, item_shape = self._flatten_and_infer(item)
            if sub_shape is None:
                sub_shape = item_shape
            elif item_shape != sub_shape:
                raise ValueError(
                    f"inconsistent (jagged) nested list: expected sub-shape "
                    f"{sub_shape}, got {item_shape}"
                )
            flat.extend(item_flat)
        return flat, (len(data),) + sub_shape

    def _to_flat_index(self, index: Union[int, Tuple[int, ...]]) -> int:
        """Convert multi-dimensional index to flat index.

        Args:
            index: Single integer or tuple of indices

        Returns:
            Flat index into self.data
        """
        # Placeholder implementation
        if isinstance(index, int):
            if self.ndim != 1:
                raise IndexError("Too few indices for array")
            return index

        if len(index) != self.ndim:
            raise IndexError(f"Expected {self.ndim} indices, got {len(index)}")

        flat_idx = 0
        for i, (idx, stride) in enumerate(zip(index, self.strides)):
            # Handle negative indices
            if idx < 0:
                idx += self.shape[i]
            if not 0 <= idx < self.shape[i]:
                raise IndexError(
                    f"index {index[i]} is out of bounds for axis {i} "
                    f"with size {self.shape[i]}"
                )
            flat_idx += idx * stride

        return flat_idx

    def _row(self, i: int) -> "Array":
        """Return the i-th sub-array along axis 0 (a copy), dropping one dim."""
        row_size = prod(self.shape[1:])
        start = i * row_size
        return Array(self.data[start : start + row_size], shape=self.shape[1:])

    def _take_axis0(self, indices) -> "Array":
        """Stack the given axis-0 positions into a new array (a copy)."""
        indices = list(indices)
        if self.ndim == 1:
            return Array([self.data[i] for i in indices], shape=(len(indices),))
        row_size = prod(self.shape[1:])
        data: List = []
        for i in indices:
            start = i * row_size
            data.extend(self.data[start : start + row_size])
        return Array(data, shape=(len(indices),) + self.shape[1:])

    def __getitem__(self, index: Union[int, slice, Tuple[int, ...]]) -> Any:
        """Index or slice along axis 0.

        - ``arr[i]``: element for 1-D, a sub-array (row, copy) for N-D.
        - ``arr[a:b:s]``: a sub-array along axis 0 (copy).

        Full integer tuples (``arr[i, j]``) return a single element. Multi-axis
        slicing is not supported yet.
        """
        if isinstance(index, slice):
            if self.ndim == 0:
                raise IndexError("too many indices for 0-d array")
            return self._take_axis0(range(*index.indices(self.shape[0])))
        if isinstance(index, int) and self.ndim > 1:
            i = index + self.shape[0] if index < 0 else index
            if not 0 <= i < self.shape[0]:
                raise IndexError(
                    f"index {index} is out of bounds for axis 0 "
                    f"with size {self.shape[0]}"
                )
            return self._row(i)
        if isinstance(index, tuple) and any(isinstance(x, slice) for x in index):
            raise NotImplementedError(
                "multi-axis slicing (e.g. arr[:, 0]) is not supported yet"
            )
        return self.data[self._to_flat_index(index)]

    def __setitem__(self, index: Union[int, Tuple[int, ...]], value: Any) -> None:
        """Set element at index.

        Args:
            index: Index or tuple of indices
            value: Value to set
        """
        if isinstance(index, slice) or (
            isinstance(index, tuple) and any(isinstance(x, slice) for x in index)
        ):
            raise NotImplementedError("slice assignment is not supported yet")
        flat_idx = self._to_flat_index(index)
        self.data[flat_idx] = value

    def __iter__(self):
        """Iterate along axis 0: scalars for 1-D, sub-arrays for N-D.

        Without an explicit ``__iter__`` Python falls back to ``__getitem__``,
        which silently yields nothing for N-D arrays. Each sub-array is a copy
        (this library has no views).
        """
        if self.ndim == 0:
            raise TypeError("iteration over a 0-d array")
        for i in range(self.shape[0]):
            yield self[i]

    def __len__(self) -> int:
        """Length along axis 0 (NumPy semantics); 0-d arrays have no length."""
        if self.ndim == 0:
            raise TypeError("len() of unsized object")
        return self.shape[0]

    def __bool__(self) -> bool:
        """Truth value: the scalar for size 1; ambiguous (error) for size > 1."""
        if self.size == 0:
            return False
        if self.size == 1:
            return bool(self.data[0])
        raise ValueError(
            "The truth value of an array with more than one element is "
            "ambiguous. Use a.any() or a.all()"
        )

    def __add__(self, other: Union["Array", int, float]) -> "Array":
        """Element-wise addition with broadcasting support.

        Args:
            other: Array or scalar to add

        Returns:
            New Array with sum
        """
        # Placeholder implementation
        if isinstance(other, (int, float)):
            # Scalar addition
            result_data = [x + other for x in self.data]
            return Array(result_data, shape=self.shape)

        if not isinstance(other, Array):
            return NotImplemented

        # Array addition with broadcasting
        flat_a, flat_b, result_shape = broadcast_flat(self, other)
        result_data = [a + b for a, b in zip(flat_a, flat_b)]
        return Array(result_data, shape=result_shape)

    def __mul__(self, other: Union["Array", int, float]) -> "Array":
        """Element-wise multiplication with broadcasting support.

        Args:
            other: Array or scalar to multiply

        Returns:
            New Array with product
        """
        # Placeholder implementation
        if isinstance(other, (int, float)):
            # Scalar multiplication
            result_data = [x * other for x in self.data]
            return Array(result_data, shape=self.shape)

        if not isinstance(other, Array):
            return NotImplemented

        # Array multiplication with broadcasting
        flat_a, flat_b, result_shape = broadcast_flat(self, other)
        result_data = [a * b for a, b in zip(flat_a, flat_b)]
        return Array(result_data, shape=result_shape)

    def __sub__(self, other: Union["Array", int, float]) -> "Array":
        """Element-wise subtraction with broadcasting support."""
        if isinstance(other, (int, float)):
            return Array([x - other for x in self.data], shape=self.shape)
        if not isinstance(other, Array):
            return NotImplemented
        flat_a, flat_b, result_shape = broadcast_flat(self, other)
        return Array([a - b for a, b in zip(flat_a, flat_b)], shape=result_shape)

    def __truediv__(self, other: Union["Array", int, float]) -> "Array":
        """Element-wise true division with broadcasting support."""
        if isinstance(other, (int, float)):
            return Array([x / other for x in self.data], shape=self.shape)
        if not isinstance(other, Array):
            return NotImplemented
        flat_a, flat_b, result_shape = broadcast_flat(self, other)
        return Array([a / b for a, b in zip(flat_a, flat_b)], shape=result_shape)

    # Addition and multiplication are commutative, so scalar-on-left works too.
    __radd__ = __add__
    __rmul__ = __mul__

    def __rsub__(self, other: Union[int, float]) -> "Array":
        """Reflected subtraction: ``other - self`` for a scalar ``other``."""
        if isinstance(other, (int, float)):
            return Array([other - x for x in self.data], shape=self.shape)
        return NotImplemented

    def __rtruediv__(self, other: Union[int, float]) -> "Array":
        """Reflected division: ``other / self`` for a scalar ``other``."""
        if isinstance(other, (int, float)):
            return Array([other / x for x in self.data], shape=self.shape)
        return NotImplemented

    def _compare(self, other, op) -> "Array":
        """Element-wise comparison returning a boolean Array (with broadcasting)."""
        if isinstance(other, (int, float)):
            return Array([op(x, other) for x in self.data], shape=self.shape)
        if not isinstance(other, Array):
            return NotImplemented
        flat_a, flat_b, result_shape = broadcast_flat(self, other)
        return Array([op(a, b) for a, b in zip(flat_a, flat_b)], shape=result_shape)

    def __eq__(self, other: Any) -> "Array":
        return self._compare(other, operator.eq)

    def __ne__(self, other: Any) -> "Array":
        return self._compare(other, operator.ne)

    def __lt__(self, other: Any) -> "Array":
        return self._compare(other, operator.lt)

    def __le__(self, other: Any) -> "Array":
        return self._compare(other, operator.le)

    def __gt__(self, other: Any) -> "Array":
        return self._compare(other, operator.gt)

    def __ge__(self, other: Any) -> "Array":
        return self._compare(other, operator.ge)

    # Element-wise == means there is no single bool identity, so arrays are
    # unhashable (same as NumPy / Python lists).
    __hash__ = None

    def __neg__(self) -> "Array":
        """Element-wise negation."""
        return Array([-x for x in self.data], shape=self.shape)

    def __pos__(self) -> "Array":
        """Element-wise unary plus."""
        return Array([+x for x in self.data], shape=self.shape)

    def __abs__(self) -> "Array":
        """Element-wise absolute value."""
        return Array([abs(x) for x in self.data], shape=self.shape)

    def __repr__(self) -> str:
        """String representation of Array."""
        return f"Array({self.data}, shape={self.shape})"
