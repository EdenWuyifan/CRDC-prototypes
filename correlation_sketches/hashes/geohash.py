import numpy as np
import pgeocode
import pygeohash as ghash


class Ghash:
    __base32 = "0123456789bcdefghjkmnpqrstuvwxyz"

    @staticmethod
    def encode(latitude: float, longitude: float, precision: int = 12) -> str:
        return ghash.encode(latitude, longitude, precision)

    @staticmethod
    def decode(geohash: str) -> tuple:
        return ghash.decode(geohash)

    @staticmethod
    def approximate_distance(geohash1: str, geohash2: str) -> float:
        return ghash.geohash_approximate_distance(geohash1, geohash2)

    @staticmethod
    def get_adjacent(geohash: str, direction: str) -> str:
        if direction not in ["right", "left", "top", "bottom"]:
            raise ValueError("Invalid direction.")
        return ghash.geohash_adjacent(geohash, direction)

    @staticmethod
    def encode_zipcode(country_code: str, zipcode: str, precision: int) -> str:
        if country_code == "" or country_code.upper() not in pgeocode.COUNTRIES_VALID:
            raise ValueError("Invalid country code.")

        nomi = pgeocode.Nominatim(country_code)
        location = nomi.query_postal_code(zipcode)
        if np.isnan(location.latitude) or np.isnan(location.longitude):
            raise ValueError(f"Invalid zipcode: {zipcode}")
        return ghash.encode(location.latitude, location.longitude, precision)

    @staticmethod
    def geohash_to_int(geohash: str) -> int:
        decimal = 0
        for i in range(len(geohash)):
            if geohash[i] not in Ghash.__base32:
                raise ValueError("Invalid geohash.")
            base32 = Ghash.__base32.index(geohash[i])

            decimal += 32 ** (len(geohash) - i - 1) * base32

        return decimal

    @staticmethod
    def int_to_geohash(decimal: int, precision: int) -> str:
        geohash = ""
        for i in range(precision):
            base32 = Ghash.__base32[decimal % 32]
            geohash = base32 + geohash
            decimal = decimal // 32
        return geohash
