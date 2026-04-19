import json
from typing import Dict


class ConfigParser:
    """Класс-парсер документа config."""

    @staticmethod
    def parse(file_path: str) -> Dict:
        """Парсит XML-файл и возвращает списки классов и агрегаций."""
        data = None
        with open(file_path, 'r') as f:
            data = json.load(f)

        return data
