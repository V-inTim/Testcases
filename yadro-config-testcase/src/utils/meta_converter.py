from src.entities.scheme_entity import ClassTag, Scheme


class ClassTagMetaConverter:
    @staticmethod
    def class_tag_to_dict(class_tag: ClassTag, scheme: Scheme) -> dict:
        """Преобразует объект ClassTag в словарь для meta.json."""
        parameters = []
        for attr_tag in class_tag.attributes:
            parameters.append({
                "name": attr_tag.name,
                "type": attr_tag.attr_type,
            })

        element = {
            "class": class_tag.name,
            "documentation": class_tag.documentation,
            "isRoot": class_tag.is_root,
            "parameters": parameters,
        }

        if not class_tag.is_root:
            min_val, max_val = ClassTagMetaConverter._get_class_multiplicity(
                class_tag.name, scheme,
            )
            element["min"] = min_val
            element["max"] = max_val

        return element

    @staticmethod
    def _get_class_multiplicity(
        class_name: str, scheme: Scheme
    ) -> tuple[str, str]:
        """Возвращает min и max multiplicity для класса."""
        for aggr in scheme.aggregations:
            if aggr.source == class_name:
                return ClassTagMetaConverter._parse_multiplicity(
                    aggr.source_multiplicity,
                )

        return None, None

    @staticmethod
    def _parse_multiplicity(mult_str: str) -> tuple[str, str]:
        """Разбирает строку multiplicity на min и max значения."""
        if '..' in mult_str:
            min_val, max_val = mult_str.split('..')
        else:
            min_val = max_val = mult_str
        return min_val, max_val
