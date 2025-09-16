from typing import Tuple

import numpy as np

from .pearson_correlation import (
    PearsonCorrelation,
)
from .utils import Estimator


class BootstrapedPearsonCorrelation(Estimator):
    """
    Implements bootstrapped Pearson correlation
    """

    @staticmethod
    def coefficient(x: np.ndarray, y: np.ndarray) -> float:
        n_bootstraps = 10000
        n = len(y)

        corr = PearsonCorrelation.coefficient(x, y)

        mean = 0
        ind = 0

        estimates = []

        for i in range(n_bootstraps):
            ind = np.random.choice(n, n)
            sr = PearsonCorrelation.coefficient(x[ind], y[ind])
            if not np.isnan(sr):
                estimates.append(sr)
            else:
                estimates.append(0)

            count = i + 1
            diff = (sr - mean) / count
            mean += diff

            abs_diff = np.abs(diff)
            if abs_diff > 0.01:
                ind += 1
            p = ind / count
            if i >= 5 and p < 0.05:
                n_bootstraps = count
                break
        estimates.sort()

        (
            corr_mean,
            corr_median,
            lb,
            ub,
        ) = BootstrapedPearsonCorrelation.createPM1ConfidentInterval(
            n_bootstraps, estimates, n
        )

        return corr_mean

    @staticmethod
    def createPM1ConfidentInterval(
        b: int, estimates: list[float], n: int
    ) -> Tuple[float, float, float, float]:
        if n < 40:
            a = 7
            c = 593
        elif n < 80:
            a = 8
            c = 592
        elif n < 180:
            a = 11
            c = 588
        elif n < 250:
            a = 14
            c = 585
        else:
            a = 15
            c = 584

        idx_lb = np.ceil((b / 599) * a)
        idx_ub = np.ceil((b / 599) * c)
        lb = estimates[int(idx_lb)]
        ub = estimates[int(idx_ub)]
        corr_median = estimates[np.ceil(b / 2) - 1]
        corr_mean = np.mean(estimates)
        return corr_mean, corr_median, lb, ub
