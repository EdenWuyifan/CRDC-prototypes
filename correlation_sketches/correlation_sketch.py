from typing import Callable, Tuple, Union

from .aggregations.aggregate_function import AggregateFunction
from .correlation.pearson_correlation import (
    PearsonCorrelation,
)
from .correlation.utils import Estimator
from .kmv.abstract_minvalue_sketch import (
    AbstractMinvalueSketch,
)
from .kmv.kmv import KMV
# from .kmv.kmv_geohash import KMV_GHASH
from .utils.join import Join
from .utils.treeset import TreeSet


class CorrelationSketch:
    """
    Source code translated from Java to Python from the original implementation by
    Santos, A., Bessa, A., Chirigati, F., Musco, C. and Freire, J., 2021, June.
    Correlation sketches for approximate join-correlation queries. In Proceedings
    of the 2021 International Conference on Management of Data (pp. 1531-1544).
    """

    def __init__(
        self,
        keys: list[str],
        values: list[float],
        cardinality: int = -1,
        budget: int = 256,
        precision: int = 8,
        estimator: Estimator = PearsonCorrelation,
        sketch: AbstractMinvalueSketch = None,
        sketch_type: str = "KMV",
        aggregator: Union[str, Callable] = "mean",
    ) -> None:
        self.cardinality = cardinality
        if sketch is not None:
            self.min_value_sketch = sketch
        else:
            if sketch_type == "KMV":
                self.min_value_sketch = KMV(max_k=budget)
            # elif sketch_type == "KMV_GHASH":
            #     self.min_value_sketch = KMV_GHASH(max_k=budget, precision=precision)
            else:
                raise ValueError("Invalid sketch type.")

        self.estimator = estimator

        if len(keys) != len(values):
            raise ValueError("Keys and values must have the same length.")

        self.aggregator = AggregateFunction(aggregator)

        self.update_all(keys, values)

    def update_all(self, keys: list[str], values: list[float]) -> None:
        self.min_value_sketch.update_all_str(keys, values, aggregator=self.aggregator)

    def set_cardinality(self, cardinality: int) -> None:
        self.cardinality = cardinality

    def cardinality(self) -> float:
        if self.cardinality != -1:
            return self.cardinality
        return self.min_value_sketch.distinct_values()

    def union_size(self, other: object) -> float:
        return self.min_value_sketch.union_size(other.min_value_sketch)

    def jaccard(self, other: object) -> float:
        return self.min_value_sketch.jaccard(other.min_value_sketch)

    def intersection_size(self, other: object) -> float:
        return self.min_value_sketch.intersection_size(other.min_value_sketch)

    def containment(self, other: object) -> float:
        return self.intersection_size(other) / self.cardinality()

    def correlation_to(self, other: object) -> float:
        return ImmutableCorrelationSketch(self).correlation_to(
            ImmutableCorrelationSketch(other)
        )

    def get_k_min_values(self) -> TreeSet:
        return self.min_value_sketch.get_k_min_values()


class ImmutableCorrelationSketch:
    def __init__(self, correlation_sketch: CorrelationSketch) -> None:
        self.correlation = correlation_sketch.estimator
        self.keys: list[int] = []
        self.values: list[float] = []

        for vh in correlation_sketch.get_k_min_values():
            self.keys.append(vh.key_hash)
            self.values.append(vh.value)

        # Zip and sort keys and values by keys
        self.keys, self.values = zip(*sorted(zip(self.keys, self.values)))

    def get_keys(self) -> list[int]:
        return self.keys

    def get_values(self) -> list[float]:
        return self.values

    def join(self, other: object) -> Join:
        # capacity reserved for potential preallocation; not needed in Python
        k = []
        x = []
        y = []
        x_idx = 0
        y_idx = 0
        while x_idx < len(self.keys) and y_idx < len(other.keys):
            if self.keys[x_idx] == other.keys[y_idx]:
                k.append(self.keys[x_idx])
                x.append(self.values[x_idx])
                y.append(other.values[y_idx])
                x_idx += 1
                y_idx += 1
            elif self.keys[x_idx] < other.keys[y_idx]:
                x_idx += 1
            else:
                y_idx += 1
        return Join(k, x, y)

    def correlation_to(self, other: object) -> Tuple[float, int]:
        join = self.join(other)
        return self.correlation.coefficient(join.x, join.y), len(join.x)
