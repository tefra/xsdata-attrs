from collections.abc import Iterator
from typing import Any, Generic, TypeVar

from attrs import NOTHING, Factory, define, field, fields, has
from xsdata.exceptions import XmlContextError
from xsdata.formats.dataclass.compat import ClassType, class_types
from xsdata.formats.dataclass.models.elements import XmlType

T = TypeVar("T", bound=object)


@define(slots=False)
class AnyElement:
    """Generic model to bind xml document data to wildcard fields.

    Args:
        qname: The element's qualified name
        text: The element's text content
        tail: The element's tail content
        children: The element's list of child elements.
        attributes: The element's key-value attribute mappings.
    """

    qname: str | None = field(default=None)
    text: str | None = field(default=None)
    tail: str | None = field(default=None)
    children: list[object] = field(factory=list, metadata={"type": XmlType.WILDCARD})
    attributes: dict[str, str] = field(
        factory=dict, metadata={"type": XmlType.ATTRIBUTES}
    )


@define(slots=False)
class DerivedElement(Generic[T]):
    """Generic model wrapper for type substituted elements.

    Example: eg. <b xsi:type="a">...</b>

    Args:
        qname: The element's qualified name
        value: The wrapped value
        type: The real xsi:type
    """

    qname: str = field()
    value: T = field()
    type: str | None = field(default=None)


class Attrs(ClassType):
    """The attrs class type."""

    @property
    def any_element(self) -> type:
        """Return the AnyElement used to bind wildcard element nodes."""
        return AnyElement

    @property
    def derived_element(self) -> type:
        """Return the DerivedElement used to bind ambiguous element nodes."""
        return DerivedElement

    def is_model(self, obj: Any) -> bool:
        """Return whether the given value is binding model."""
        clazz = obj if isinstance(obj, type) else type(obj)

        # With slots, attrs creates a new class and marks the one it replaces
        return has(clazz) and "__attrs_base_of_slotted__" not in clazz.__dict__

    def verify_model(self, obj: Any):
        """Verify the given value is a binding model.

        Args:
            obj: The input model instance

        Raises:
            XmlContextError: if not supported
        """
        if not self.is_model(obj):
            raise XmlContextError(f"Type '{obj}' is not an attrs model.")

    def get_fields(self, obj: Any) -> Iterator[Any]:
        """Return the models fields in the correct mro ordering."""
        clazz = obj if isinstance(obj, type) else type(obj)

        # Emulate dataclasses fields ordering
        result: dict[str, Any] = {}
        for base in reversed(clazz.__mro__):
            if has(base):
                result.update((f.name, f) for f in fields(base))

        yield from result.values()

    def default_value(self, field: Any, default: Any | None = None) -> Any:
        """Return the default value or factory of the given model field."""
        res = field.default
        if res is NOTHING:
            return default

        if isinstance(res, Factory):  # type: ignore
            return res.factory

        return res

    def default_choice_value(self, choice: dict) -> Any:
        """Return the default value or factory of the given model field choice."""
        factory = choice.get("factory")
        if callable(factory):
            return factory

        return choice.get("default")


class_types.register("attrs", Attrs())
