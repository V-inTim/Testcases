import xml.etree.ElementTree as ET

from src.entities.scheme_entity import (
    Scheme,
    ClassTag,
    AttributeTag,
    AggregationTag,
)


class SchemaParser:
    """Класс-парсер документа схемы."""

    @classmethod
    def parse(cls, file_path: str) -> Scheme:
        """Парсит XML-файл и возвращает списки классов и агрегаций."""

        tree = ET.parse(file_path)  # input/impulse_test_input.xml
        root = tree.getroot()

        classes = cls._parse_class_tags(root.findall('Class'))
        aggregations = cls._parse_aggregation_tags(root.findall('Aggregation'))
        scheme = Scheme(classes, aggregations)

        return scheme

    @classmethod
    def _parse_class_tags(
        cls, class_tags: list[ET.Element],
    ) -> dict[str, ClassTag]:
        """Парсит теги классов и возвращает список объектов ClassTag."""

        classes = {}
        for class_tag in class_tags:
            is_root = (
                True if class_tag.attrib.get('isRoot') == 'true' else False
            )
            class_obj = ClassTag(
                name=class_tag.attrib.get('name'),
                documentation=class_tag.attrib.get('documentation'),
                is_root=is_root,
            )
            attribute_tags = class_tag.findall('Attribute')
            class_obj.attributes = (
                cls._parse_attribute_tags(attribute_tags)
            )
            classes[class_obj.name] = class_obj
        return classes

    @staticmethod
    def _parse_attribute_tags(
        attribute_tags: list[ET.Element],
    ) -> list[AttributeTag]:
        """Парсит теги атрибутов и возвращает список объектов AttributeTag."""

        attributes = []
        for attr_tag in attribute_tags:
            attr_obj = AttributeTag(
                name=attr_tag.attrib.get('name'),
                attr_type=attr_tag.attrib.get('type'),
            )
            attributes.append(attr_obj)
        return attributes

    @staticmethod
    def _parse_aggregation_tags(
        aggregation_tags: list[ET.Element],
    ) -> list[AggregationTag]:
        """Парсит теги связей и возвращает список объектов AggregationTag."""

        aggregations = []
        for aggr_tag in aggregation_tags:
            aggr_obj = AggregationTag(
                source=aggr_tag.attrib.get('source'),
                target=aggr_tag.attrib.get('target'),
                source_multiplicity=aggr_tag.attrib.get('sourceMultiplicity'),
                target_multiplicity=aggr_tag.attrib.get('targetMultiplicity'),
            )
            aggregations.append(aggr_obj)
        return aggregations
