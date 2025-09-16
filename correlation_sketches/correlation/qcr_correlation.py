import numpy as np

from .utils import Estimator


class QCRCorrelation(Estimator):
    """
    Implements Quadrant Count Ratio (QCR) correlation.
    """

    @staticmethod
    def coefficient(x: np.ndarray, y: np.ndarray) -> float:
        """
        Returns the QCR correlation between two vectors.
        """
        if len(x) != len(y):
            raise ValueError("Input vectors must have the same length")

        x_mean = np.mean(x)
        y_mean = np.mean(y)

        q1 = 0
        q2 = 0
        q3 = 0
        q4 = 0

        for i in range(len(x)):
            if x[i] > x_mean and y[i] > y_mean:
                q1 += 1
            elif x[i] > x_mean and y[i] < y_mean:
                q2 += 1
            elif x[i] < x_mean and y[i] > y_mean:
                q3 += 1
            elif x[i] < x_mean and y[i] < y_mean:
                q4 += 1

        return (q1 + q3 - q2 - q4) / (q1 + q2 + q3 + q4)

    @staticmethod
    def p_value_one_tailed(x: np.ndarray, y: np.ndarray) -> float:
        """
        Returns the one-tailed p-value of the QCR correlation between two vectors.
        """
        if len(x) != len(y):
            raise ValueError("Input vectors must have the same length")

        qcr = QCRCorrelation.coefficient(x, y)
        return (1 + qcr) / 2
