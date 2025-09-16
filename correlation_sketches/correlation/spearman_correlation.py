import numpy as np
from scipy.stats import rankdata

from .pearson_correlation import (
    PearsonCorrelation,
)
from .utils import Estimator


class SpearmanCorrelation(Estimator):
    """
    Implements Spearman correlation
    """

    @staticmethod
    def coefficient(x: np.ndarray, y: np.ndarray) -> float:
        """
        Returns the Spearman correlation
        """
        if len(x) != len(y):
            raise ValueError("Input vectors must have the same length")

        x_rank = rankdata(sorted(x))
        y_rank = rankdata(sorted(y))

        return PearsonCorrelation.coefficient(x_rank, y_rank)
