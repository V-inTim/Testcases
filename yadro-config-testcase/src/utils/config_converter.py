from src.entities.scheme_entity import ClassTag
import xml.etree.ElementTree as ET


class ClassTagXmlConverter:
    """Класс для преобразования ClassTag в XML-элементы."""

    @staticmethod
    def class_tag_to_xml(class_tag: ClassTag) -> ET.Element:
        """Преобразует объект ClassTag в ET.Element."""

        class_element = ET.Element(class_tag.name)
        for attr_tag in class_tag.attributes:
            attr_element = ET.SubElement(class_element, attr_tag.name)
            attr_element.text = attr_tag.attr_type

        return class_element
