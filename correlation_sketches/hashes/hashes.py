import hashlib
import math

import mmh3


class Hashes:
    HASH_FUNCTIONS = {
        "md5": hashlib.md5,
        "sha1": hashlib.sha1,
        "sha256": hashlib.sha256,
        "sha512": hashlib.sha512,
        "mmh3": mmh3.hash,
    }

    """
    The inverse golden ratio as a fraction. This has higher precision than using the formula:
    (Math.sqrt(5.0) - 1.0) / 2.0.

    The golden ratio constant, i.e., (Math.sqrt(5) + 1) / 2.
    """
    INVERSE_GOLDEN_RATIO = 0.6180339887498949025
    GOLDEN_RATIO = INVERSE_GOLDEN_RATIO + 1

    @staticmethod
    def murmur3_32(values: list[str]) -> list[int]:
        """
        Hashes a list of values using the Murmur3 32-bit hash function.
        """
        return [mmh3.hash(value) for value in values]

    @staticmethod
    def murmur3_32(value: str) -> int:
        """
        Hashes a single value using the Murmur3 32-bit hash function.
        """
        return mmh3.hash(value)

    @staticmethod
    def grm(hash: int) -> float:
        """
        Applies the golden ratio hash function to a given hash value.
        """
        h = (hash + 1) * Hashes.GOLDEN_RATIO
        return h - math.floor(h)
