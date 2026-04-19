import json
from typing import Dict


class DeltaGenerator:
    """Класс генерации документа-схемы."""

    @classmethod
    def generate(
        cls,
        file_path: str,
        config: dict[str, str],
        patched_config: dict[str, str],
    ) -> Dict:
        """Генерирует документ-схему."""
        additions = cls._identify_additions(
            config, patched_config,
        )
        deletions = cls._identify_deletions(
            config, patched_config,
        )
        updates = cls._identify_updates(
            config, patched_config,
        )
        data = {
            "additions": additions,
            "deletions": deletions,
            "updates": updates,
        }

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f,  indent=4, ensure_ascii=False)

    @staticmethod
    def _identify_additions(
        config: dict[str, str],
        patched_config: dict[str, str],
    ) -> dict[str, str]:
        """Определяет добавленные."""
        config_keys = set(config.keys())
        patched_config_keys = set(patched_config.keys())
        new_keys = patched_config_keys - config_keys

        data = []
        for key in new_keys:
            data.append({
                "key": key,
                "value": patched_config[key],
            })
        return data

    @staticmethod
    def _identify_deletions(
        config: dict[str, str],
        patched_config: dict[str, str],
    ) -> list[str]:
        """Определяет удаленные."""
        config_keys = set(config.keys())
        patched_config_keys = set(patched_config.keys())
        deleted_keys = config_keys - patched_config_keys

        return [key for key in deleted_keys]

    @staticmethod
    def _identify_updates(
        config: dict[str, str],
        patched_config: dict[str, str],
    ) -> dict[str, str]:
        """Определяет измененные."""
        config_keys = set(config.keys())
        patched_config_keys = set(patched_config.keys())
        usual_keys = config_keys & patched_config_keys

        data = []
        for key in usual_keys:
            if config[key] != patched_config[key]:
                data.append({
                    "key": key,
                    "from": config[key],
                    "to": patched_config[key],
                })
        return data
