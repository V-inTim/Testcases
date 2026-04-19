

class AttributeTag:
    """Класс для тега attribute в config."""

    _name: str
    _attr_type: str

    def __init__(self, name: str, attr_type: str):
        self._name = name
        self._attr_type = attr_type

    @property
    def name(self):
        return self._name

    @property
    def attr_type(self):
        return self._attr_type


class ClassTag:
    """Класс для тега class в config."""

    _name: str
    _is_root: bool
    _documentation: str
    _attributes: list[AttributeTag]

    def __init__(self, name: str, documentation: str, is_root: bool):
        self._name = name
        self._documentation = documentation
        self._is_root = is_root

    @property
    def attributes(self):
        return self._attributes

    @attributes.setter
    def attributes(self, attributes):
        self._attributes = attributes

    @property
    def is_root(self):
        return self._is_root

    @property
    def name(self):
        return self._name

    @property
    def documentation(self):
        return self._documentation


class AggregationTag:
    """Класс для тега aggregation в config."""

    _source: str
    _target: str
    _source_multiplicy: str
    _target_multiplicy: str

    def __init__(
        self,
        source: str,
        target: str,
        source_multiplicity: str,
        target_multiplicity: str,
    ):
        self._source = source
        self._target = target
        self._source_multiplicity = source_multiplicity
        self._target_multiplicity = target_multiplicity

    @property
    def source(self):
        return self._source

    @property
    def target(self):
        return self._target

    @property
    def source_multiplicity(self):
        return self._source_multiplicity

    @property
    def target_multiplicity(self):
        return self._target_target_multiplicity


class Scheme:
    """
    Класс хранения классов и связей.
    Для удобной передачи.
    """

    _aggregations: list[AggregationTag]
    _classes: dict[str, ClassTag]

    def __init__(
        self,
        classes: dict[str, ClassTag],
        aggregations: list[AggregationTag],
    ):
        self._classes = classes
        self._aggregations = aggregations

    @property
    def classes(self):
        return self._classes

    @property
    def aggregations(self):
        return self._aggregations
