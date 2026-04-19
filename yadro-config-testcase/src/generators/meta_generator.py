import json

from src.entities.scheme_entity import Scheme
from src.utils.meta_converter import ClassTagMetaConverter


class MetaGenerator:
    """Класс генерации документа meta."""

    @classmethod
    def generate(cls, file_path: str, scheme: Scheme):
        """Генерирует документ meta."""
        data = []
        for class_tag in scheme.classes.values():
            element = ClassTagMetaConverter.class_tag_to_dict(
                class_tag, scheme,
            )
            cls._add_aggregations(scheme, element)
            data.append(element)

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f,  indent=4, ensure_ascii=False)

    @staticmethod
    def _add_aggregations(
        scheme: Scheme,
        element: dict,
    ):
        """Добавляет зависимости элемента в параметры."""
        parent_name = element['class']
        for aggr in scheme.aggregations:
            if aggr.target != parent_name:
                continue

            child_tag = scheme.classes[aggr.source]
            element["parameters"].append({
                "name": child_tag.name,
                "type": "class",
            })
