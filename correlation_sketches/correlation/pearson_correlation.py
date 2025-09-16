import numpy as np
from scipy import stats

from .utils import Estimator


class PearsonCorrelation(Estimator):
    TINY: float = 1e-25

    @staticmethod
    def coefficient(x: np.ndarray, y: np.ndarray) -> float:
        if len(x) != len(y):
            raise ValueError("Input vectors must have the same length")

        # mean_x = np.mean(x)
        # mean_y = np.mean(y)
        # sxx = 0
        # syy = 0
        # for i in range(len(x)):
        #     sxx += (x[i] - mean_x) ** 2
        #     syy += (y[i] - mean_y) ** 2
        # if sxx < PearsonCorrelation.TINY or syy < PearsonCorrelation.TINY:
        #     return np.nan
        if len(x) < 2 or len(y) < 2:
            # print(f"[ERROR][Pearson] too short x: {x}, y: {y}")
            return np.nan
        return stats.pearsonr(x, y)[0]

    @staticmethod
    def p_value_one_tailed(x: np.ndarray, y: np.ndarray) -> float:
        if len(x) != len(y):
            raise ValueError("Input vectors must have the same length")

        return stats.pearsonr(x, y)[1] / 2

    @staticmethod
    def p_value_two_tailed(x: np.ndarray, y: np.ndarray) -> float:
        if len(x) != len(y):
            raise ValueError("Input vectors must have the same length")

        return stats.pearsonr(x, y)[1]

    @staticmethod
    def t_score(coeff: float, sample_size: int) -> float:
        degrees_of_freedom = sample_size - 2
        return np.abs(coeff) * np.sqrt(degrees_of_freedom / (1 - coeff**2))

    @staticmethod
    def is_significant(
        coeff: float, sample_size: int, significance_level: float
    ) -> bool:
        degrees_of_freedom = sample_size - 2
        critical_value = stats.t.ppf(1 - significance_level, degrees_of_freedom)
        t_score = PearsonCorrelation.t_score(coeff, sample_size)
        return t_score >= critical_value
