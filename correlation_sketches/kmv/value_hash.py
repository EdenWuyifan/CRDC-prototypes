class ValueHash:
    def __init__(self, key_hash: int, unit_hash: float, value: float) -> None:
        self.key_hash = key_hash
        self.unit_hash = unit_hash
        self.value = value

    def update(self, value: float) -> None:
        self.value = value

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, ValueHash):
            return False
        return self.key_hash == value.key_hash

    def __gt__(self, value: object) -> bool:
        if not isinstance(value, ValueHash):
            return False
        return self.unit_hash > value.unit_hash

    def __lt__(self, value: object) -> bool:
        if not isinstance(value, ValueHash):
            return False
        return self.unit_hash < value.unit_hash

    def __ge__(self, value: object) -> bool:
        if not isinstance(value, ValueHash):
            return False
        return self.unit_hash >= value.unit_hash

    def __le__(self, value: object) -> bool:
        if not isinstance(value, ValueHash):
            return False
        return self.unit_hash <= value.unit_hash

    def __ne__(self, value: object) -> bool:
        if not isinstance(value, ValueHash):
            return False
        return self.key_hash != value.key_hash

    def __str__(self) -> str:
        return f"ValueHash(key_hash={self.key_hash}, unit_hash={self.unit_hash}, value={self.value})"
