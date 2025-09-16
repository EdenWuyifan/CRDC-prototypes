from ..hashes.hashes import Hashes
from .abstract_minvalue_sketch import (
    AbstractMinvalueSketch,
)
from ..utils.treeset import TreeSet


class KMV(AbstractMinvalueSketch):
    """
    Implements the KMV synopsis from the paper "On Synopsis for distinct-value estimation under
    multiset operations" by Beyer et. at, SIGMOD, 2017.
    """

    DEFAULT_K: int = 256

    def __init__(self, max_k: int = DEFAULT_K):
        super().__init__()
        self.max_k = max_k

    def update(self, hash: int, value: float) -> None:
        hu = Hashes.grm(hash)

        if len(self.k_min_values) < self.max_k:
            vh = self.create_or_update_value_hash(hash, value, hu)
            self.k_min_values.add(vh)
            if hu > self.kth_value:
                self.kth_value = hu
        elif hu < self.kth_value:
            vh = self.create_or_update_value_hash(hash, value, hu)
            self.k_min_values.add(vh)
            to_remove = self.k_min_values.pop()
            if to_remove.key_hash in self.value_hash_map:
                self.value_hash_map.pop(to_remove.key_hash)
            self.kth_value = self.k_min_values[-1].unit_hash

    @staticmethod
    def compute_k(x: object, y: object) -> int:
        x_size = len(x.k_min_values)
        y_size = len(y.k_min_values)
        k = min(x_size, y_size)
        if k < 1:
            raise ValueError("Both sketches must have at least one element.")
        return k

    @staticmethod
    def kth_value_of_union(x: TreeSet, y: TreeSet) -> float:
        union = x.clone()
        union.addAll(y)

        k = min(len(x), len(y))
        return union[k - 1].unit_hash

    def intersection_size(self, other: object) -> float:
        """
        Returns the intersection size of two KMV sketches.
        """
        k = KMV.compute_k(self, other)
        p = (
            AbstractMinvalueSketch.interaction_size(
                self.k_min_values, other.k_min_values
            )
            / k
        )
        kth_value = KMV.kth_value_of_union(self.k_min_values, other.k_min_values)
        u = (k - 1) / kth_value
        return p * u

    def union_size(self, other: object) -> float:
        """
        Returns the union size of two KMV sketches.
        """
        k = KMV.compute_k(self, other)
        kth_value = KMV.kth_value_of_union(self.k_min_values, other.k_min_values)
        return (k - 1) / kth_value

    def jaccard(self, other: object) -> float:
        """
        Returns the Jaccard similarity of two KMV sketches.
        """
        k = KMV.compute_k(self, other)
        intersection = self.intersection_size(other)
        return intersection / k
