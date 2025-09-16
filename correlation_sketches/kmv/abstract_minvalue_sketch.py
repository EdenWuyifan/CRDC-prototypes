import numpy as np

from ..aggregations.aggregate_function import AggregateFunction
from ..hashes.hashes import Hashes
from .value_hash import ValueHash
from ..utils.treeset import TreeSet


class AbstractMinvalueSketch:
    """
    Abstract class for min-value sketches.
    """

    def __init__(self) -> None:
        self.k_min_values: TreeSet = TreeSet([])
        self.value_hash_map: dict[int, ValueHash] = {}
        self.kth_value: float = -np.inf

    def update(self, hash: int, value: float) -> None:
        pass

    def update_str(self, key: str, value: float) -> None:
        if key is None or key == "":
            raise ValueError("Key cannot be None or empty.")
        key_hash = Hashes.murmur3_32(key)
        self.update(key_hash, value)

    def update_all_str(
        self, keys: list[str], values: list[float], aggregator: AggregateFunction
    ) -> None:
        if len(keys) != len(values):
            raise ValueError("Keys and values must have the same length.")

        # Aggregate all keys and values
        keys, values = aggregator.aggregate_all(keys, values)

        for i in range(len(keys)):
            self.update_str(keys[i], values[i])

    def update_all(
        self, hashed_keys: list[int], values: list[float], aggregator: AggregateFunction
    ) -> None:
        if len(hashed_keys) != len(values):
            raise ValueError("Keys and values must have the same length.")

        # Aggregate all keys and values
        hashed_keys, values = aggregator.aggregate_all(hashed_keys, values)

        for i in range(len(hashed_keys)):
            self.update(hashed_keys[i], values[i])

    def distinct_values(self) -> float:
        return (len(self.k_min_values) - 1) / self.kth_value

    def get_k_min_values(self) -> TreeSet:
        return self.k_min_values

    def create_or_update_value_hash(
        self, hash: int, value: float, hu: float
    ) -> ValueHash:
        if hash in self.value_hash_map:
            vh = self.value_hash_map[hash]
            vh.update(value)
        else:
            vh = ValueHash(key_hash=hash, unit_hash=hu, value=value)
            self.value_hash_map[hash] = vh

        return vh

    @staticmethod
    def interaction_size(x: TreeSet, y: TreeSet) -> float:
        intersection = x.clone()
        intersection.retainAll(y)
        return len(intersection)
