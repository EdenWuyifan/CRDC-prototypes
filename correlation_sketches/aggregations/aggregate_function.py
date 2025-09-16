from typing import Callable, Tuple, Union


class AggregateFunction:
    BUILD_IN_AGGREGATIONS = {
        "sum": sum,
        "mean": lambda x: sum(x) / len(x),
        "max": max,
        "min": min,
        "median": lambda x: sorted(x)[len(x) // 2],
        "std": lambda x: (sum([(i - sum(x) / len(x)) ** 2 for i in x]) / len(x)) ** 0.5,
        "first": lambda x: x[0],
        "last": lambda x: x[-1],
        "count": lambda x: len(x),
    }

    def __init__(self, method: Union[str, Callable] = "mean") -> None:
        if isinstance(method, str):
            if method not in self.BUILD_IN_AGGREGATIONS:
                raise ValueError(f"Method {method} is not supported.")
            self.method = self.BUILD_IN_AGGREGATIONS[method]
        else:
            self.method = method

    def aggregate(self, x: list[float]) -> float:
        return self.method(x)

    def aggregate_all(self, keys: list[str], values: list[float]) -> Tuple[str, float]:
        result = {}
        values_agg = []
        for key, value in zip(keys, values):
            if key not in result:
                result[key] = []
            result[key].append(value)
        for key in keys:
            values_agg.append(self.aggregate(result[key]))
        return keys, values_agg
