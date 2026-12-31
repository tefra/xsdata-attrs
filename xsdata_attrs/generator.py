from xsdata.formats.dataclass.filters import Filters
from xsdata.formats.dataclass.generator import DataclassGenerator
from xsdata.models.config import GeneratorConfig, OutputFormat


class AttrsGenerator(DataclassGenerator):
    """Python attrs classes code generator.

    Args:
        config: The generator config instance

    Attributes:
        env: The jinja2 environment instance
        filters: The template filters instance
    """

    @classmethod
    def init_filters(cls, config: GeneratorConfig) -> Filters:
        """Initialize the filters instance by the generator configuration."""
        return AttrsFilters(config)


class AttrsFilters(Filters):
    FACTORY_KEY = "factory"

    @classmethod
    def build_class_annotation(cls, fmt: OutputFormat) -> str:
        """Build the class annotations."""
        result = super().build_class_annotation(fmt).replace("@dataclass", "@define")
        # attrs.define enables slots by default, xsdata doesn't
        if fmt.slots:
            return result.replace("slots=True, ", "")

        return result.replace("kw_only=True", "slots=False, kw_only=True")

    def class_name(self, name: str) -> str:
        """Class name filter.

        Suffix the `define` name, it shadows the decorator of the next classes.
        """
        result = super().class_name(name)
        if result == "define":
            return super().class_name(f"{name}_{self.class_safe_prefix}")

        return result

    def field_name(self, name: str, class_name: str) -> str:
        """Field name filter.

        Suffix the `define` name, it shadows the decorator of the inner classes.
        """
        result = super().field_name(name, class_name)
        if result == "define":
            return super().field_name(f"{name}_{self.field_safe_prefix}", class_name)

        return result

    @classmethod
    def build_import_patterns(cls) -> dict[str, dict]:
        """Build import search patterns."""
        patterns = super().build_import_patterns()
        del patterns["dataclasses"]
        attrs = {"define": ["@define"], "field": [" = field("]}
        return {"attrs": attrs, **patterns}
