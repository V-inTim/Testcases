import xml.etree.ElementTree as ET
from xml.dom import minidom

from src.entities.scheme_entity import Scheme
from src.utils.config_converter import ClassTagXmlConverter


class ConfigGenerator:
    """Класс генерации документа-схемы."""

    @classmethod
    def generate(cls, file_path: str, scheme: Scheme):
        """Генерирует документ-схему."""

        root_tag = next(
            (elem for elem in scheme.classes.values()
                if elem.is_root),
            None,
        )
        if root_tag is None:
            raise ValueError("Корневой элемент не найден.")
        root = ClassTagXmlConverter.class_tag_to_xml(root_tag)
        cls._add_elements(scheme, root)

        xml_str = ET.tostring(root, encoding="utf-8")

        dom = minidom.parseString(xml_str)
        pretty_xml = dom.toprettyxml(indent="  ", encoding="utf-8")

        with open(file_path, "wb") as f:
            f.write(pretty_xml)

    @classmethod
    def _add_elements(
        cls,
        scheme: Scheme,
        parent: ET.Element,
    ):
        """Добавляет дочерние элементы."""
        parent_name = parent.tag

        for aggr in scheme.aggregations:
            if aggr.target != parent_name:
                continue

            child_tag = scheme.classes[aggr.source]

            child = ClassTagXmlConverter.class_tag_to_xml(child_tag)
            parent.append(child)

            cls._add_elements(scheme, child)

            if len(child) == 0:
                child.text = ' '
