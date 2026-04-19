from typing import Dict, List
import json

from src.entities.config_entity import (
    Delta,
    Addition,
    Update,
)


class PatchedConfigGenerator:
    """Класс генерации документа patched_config."""

    @classmethod
    def generate(cls, file_path: str, config: Dict, delta: Delta):
        """Генерирует документ meta."""
        cls._write_additions(config, delta.additions)
        cls._remove_deletions(config, delta.deletions)
        cls._update_fields(config, delta.updates)

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(config, f,  indent=4, ensure_ascii=False)

    @staticmethod
    def _write_additions(config: Dict, additions: List[Addition]):
        """Вписывает добавления в config."""
        for addition in additions:
            config[addition.key] = addition.value

    @staticmethod
    def _remove_deletions(config: Dict, deletions: List[str]):
        """Убирает удаленное из config."""
        for key in deletions:
            config.pop(key)

    @staticmethod
    def _update_fields(config: Dict, updates: List[Update]):
        """Убирает удаленное из config."""
        for update in updates:
            config[update.key] = update.to_value
