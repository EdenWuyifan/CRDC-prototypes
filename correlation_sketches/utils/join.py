class Join:
    def __init__(self, keys: list[int], x: list[float], y: list[float]):
        self.keys = keys
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f"Join(keys={self.keys}, x={self.x}, y={self.y})"
