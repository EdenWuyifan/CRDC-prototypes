import numpy as np

from .utils import Estimator


class QNCorrelation(Estimator):
    """
    Implements the robust correlation based on principal component variances described in
    "Shevlyakov, G.L. and Oja, H., 2016. Robust correlation: Theory and applications (Vol. 3). John
    Wiley &amp; Sons". This implementation uses the robust Qn scale estimator proposed in Peter J.
    Rousseeuw and Christophe Croux (1993).
    """

    @staticmethod
    def coefficient(x: np.ndarray, y: np.ndarray) -> float:
        pass
