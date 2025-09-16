from typing import Tuple, Union

from ..aggregations.aggregate_function import AggregateFunction
from ..hashes.geohash import Ghash
from ..hashes.hashes import Hashes
from .abstract_minvalue_sketch import (
    AbstractMinvalueSketch,
    ValueHash,
)
from .kmv import KMV
from ..utils.treeset import TreeSet

"""
[a-z|0-9] geohash encoding
"""


class KMV_GHASH(KMV):
    DEFAULT_K: int = 256
    DEFAULT_PRECISION: int = 5

    def __init__(
        self,
        max_k: int = DEFAULT_K,
        precision: int = DEFAULT_PRECISION,
        country_code: str = "US",
    ):
        super().__init__(max_k)
        self.precision = precision
        self.country_code = country_code

    # override
    def update_all_str(
        self,
        keys: list[Union[str, Tuple[float, float]]],
        values: list[float],
        aggregator: AggregateFunction,
        country_code: str = "US"
    ) -> None:
        # Check if keys are longitude and latitude
        if all(isinstance(key, tuple) for key in keys):
            keys = [
                Ghash.geohash_to_int(Ghash.encode(key[0], key[1], self.precision))
                for key in keys
            ]
        # Check if keys are zipcodes
        elif all(isinstance(key, str) for key in keys):
            keys = [
                Ghash.geohash_to_int(Ghash.encode_zipcode(country_code, key, self.precision))
                for key in keys
            ]

        self.update_all(keys, values, aggregator)
