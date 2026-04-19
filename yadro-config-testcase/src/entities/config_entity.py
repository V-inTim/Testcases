from typing import List
from dataclasses import dataclass


@dataclass
class Addition:
    """Класса для хранения добавлений из Delta."""

    _key: str
    _value: str

    @property
    def key(self):
        return self._key

    @property
    def value(self):
        return self._value


@dataclass
class Update:
    """Класса для хранения обновлений из Delta."""

    _key: str
    _from_value: str
    _to_value: str

    @property
    def key(self):
        return self._key

    @property
    def from_value(self):
        return self._from_value

    @property
    def to_value(self):
        return self._to_value


@dataclass
class Delta:
    """
    Класса для хранения данных Delta.
    Для удобной передачи.
    """

    _additions: List[Addition]
    _deletions: List[str]
    _updates: List[Update]

    @property
    def additions(self):
        return self._additions

    @property
    def deletions(self):
        return self._deletions

    @property
    def updates(self):
        return self._updates
