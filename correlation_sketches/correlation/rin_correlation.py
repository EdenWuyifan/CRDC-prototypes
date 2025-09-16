import numpy as np

from .utils import Estimator


class RinCorrelation(Estimator):
    """
    Applies the RIN transformation to the input vectors and computes the Pearson's correlation
    coefficient of transformed values. The RIN transformation produces approximate normality in the
    sample regardless of the original distribution shape, so long as ties are rare and the sample
    size is reasonable.
    """

    @staticmethod
    def coefficient(x: np.ndarray, y: np.ndarray) -> float:
        pass
