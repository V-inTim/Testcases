import json
from typing import List

from src.entities.config_entity import (
    Addition,
    Update,
    Delta,
)


class DeltaParser:
    """Класс-парсер документа схемы."""

    @classmethod
    def parse(
        cls, file_path: str
    ) -> Delta:
        """Парсит delta-файл и возвращает Delta."""
        data = None
        with open(file_path, 'r') as f:
            data = json.load(f)

        additions = cls._parse_additions(data["additions"])
        deletions = data["deletions"]
        updates = cls._parse_updates(data["updates"])

        return Delta(additions, deletions, updates)

    @staticmethod
    def _parse_additions(additions: List) -> List[Addition]:
        """Парсит добавления и возвращает список Addition."""
        return [Addition(a["key"], a["value"]) for a in additions]

    @staticmethod
    def _parse_updates(updates: List) -> List[Update]:
        """Парсит удаленные и возвращает список Update."""
        return [Update(u["key"], u["from"], u["to"]) for u in updates]
