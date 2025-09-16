import logging
import re
from typing import Optional, Union

import datamart_profiler
import pandas as pd
from rapidfuzz import fuzz, utils

logger = logging.getLogger(__name__)


def profile_geo_attrs(df: pd.DataFrame) -> Optional[pd.Series]:
    profiled_data = datamart_profiler.process_dataset(
        df, coverage=False, indexes=False
    )["columns"]

    geo_keys = None
    geo_coordinates_col = None
    point_format = None
    zipcode_col = None

    # Check if the dataset contains geo attributes
    for column in profiled_data:
        col_name = column["name"]
        structural_type = column["structural_type"]
        if structural_type == "http://schema.org/GeoCoordinates":
            logger.info(f"GeoCoordinates found in the dataset: {col_name}")
            geo_coordinates_col = col_name
            point_format = column["point_format"]  # "long,lat" or "lat,long"

        elif (
            fuzz.WRatio("zipcode", col_name, processor=utils.default_process) > 85
            or fuzz.WRatio("postalcode", col_name, processor=utils.default_process) > 85
        ):
            logger.info(f"Zipcode found in the dataset: {col_name}")
            zipcode_col = col_name

        else:
            logger.info("No geo attributes found in the dataset")

    # Extract geo keys from the dataset
    if geo_coordinates_col is not None:
        pattern = r"\(\s*(-?\d+\.\d+)\s*?.\s*(-?\d+\.\d+)\s*\)"

        def parse_geo_coordinates(x: str) -> tuple:
            try:
                geo_key = re.findall(pattern, x)[0]
                geo_key = tuple(map(float, geo_key))
            except:
                geo_key = (89.99, 89.99)

            if point_format == "long,lat":
                geo_key = geo_key[::-1]
            return geo_key

        geo_keys = df[geo_coordinates_col].apply(parse_geo_coordinates)

    elif zipcode_col is not None:

        def parse_zipcode(x: Union[str, int, float]) -> str:
            try:
                if isinstance(x, float):
                    x = int(x)
                zipcode = re.findall(r"^[0-9]{5}$", str(x))[0]
            except Exception as inst:
                print(inst)
                zipcode = "00000"
            return zipcode

    return geo_keys
