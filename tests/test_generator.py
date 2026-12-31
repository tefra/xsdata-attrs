from contextlib import chdir
from pathlib import Path
from tempfile import TemporaryDirectory

from click.testing import CliRunner
from xsdata.cli import cli
from xsdata.formats.dataclass.serializers.config import SerializerConfig
from xsdata.models.config import DocstringStyle, GeneratorConfig, OutputFormat
from xsdata.utils.testing import (
    AttrFactory,
    ClassFactory,
    FactoryTestCase,
    load_class,
)
from xsdata.utils.text import original_case

from xsdata_attrs.bindings import XmlParser, XmlSerializer
from xsdata_attrs.generator import AttrsFilters


class AttrsGeneratorTests(FactoryTestCase):
    def test_generator(self):
        runner = CliRunner()
        schema = Path(__file__).parent.joinpath("fixtures/schemas/po.xsd")

        with chdir(Path(__file__).parent.parent):
            result = runner.invoke(
                cli,
                [
                    "generate",
                    str(schema),
                    "--package",
                    "tests.fixtures.po.models",
                    "--structure-style=single-package",
                    "--output",
                    "attrs",
                    "--config",
                    "tests/fixtures/attrs.conf.xml",
                ],
            )

        self.assertIsNone(result.exception)

        clazz = load_class(result.output, "PurchaseOrder")
        sample = schema.with_suffix(".xml").read_text()
        serializer = XmlSerializer(config=SerializerConfig(indent="  "))
        obj = XmlParser().from_string(sample, clazz)

        self.assertEqual(sample, serializer.render(obj, ns_map={None: "foo"}))

    def test_generator_with_names_that_clash_with_attrs(self):
        schema = """
        <xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
          <xs:element name="root">
            <xs:complexType>
              <xs:sequence>
                <xs:element name="attr" type="xs:string"/>
                <xs:element name="define" type="xs:string"/>
                <xs:element name="inner">
                  <xs:complexType>
                    <xs:sequence>
                      <xs:element name="field" type="xs:string"/>
                    </xs:sequence>
                  </xs:complexType>
                </xs:element>
              </xs:sequence>
            </xs:complexType>
          </xs:element>
        </xs:schema>
        """
        xml = (
            "<root><attr>a</attr><define>b</define>"
            "<inner><field>c</field></inner></root>"
        )

        with TemporaryDirectory() as tmp, chdir(tmp):
            Path("clash.xsd").write_text(schema)
            args = ["generate", "clash.xsd", "--package", "clash", "--output", "attrs"]
            result = CliRunner().invoke(cli, args)
            self.assertIsNone(result.exception)

            obj = XmlParser().from_string(xml, load_class(result.output, "Root"))

        self.assertEqual("b", obj.define_value)
        serializer = XmlSerializer(config=SerializerConfig(xml_declaration=False))
        self.assertEqual(xml, serializer.render(obj))


class AttrsFiltersTests(FactoryTestCase):
    def setUp(self):
        super().setUp()
        self.filters = AttrsFilters(GeneratorConfig())

    def test_build_class_annotation(self):
        fmt = OutputFormat(value="attrs")
        self.assertEqual(
            "@define(slots=False, kw_only=True)",
            AttrsFilters.build_class_annotation(fmt),
        )

        fmt = OutputFormat(value="attrs", slots=True, frozen=True, unsafe_hash=True)
        self.assertEqual(
            "@define(unsafe_hash=True, frozen=True, kw_only=True)",
            AttrsFilters.build_class_annotation(fmt),
        )

    def test_class_name(self):
        self.filters.class_case = original_case
        self.assertEqual("define_type", self.filters.class_name("define"))

    def test_field_definition_keeps_the_metadata_values(self):
        self.filters.docstring_style = DocstringStyle.ACCESSIBLE
        attr = AttrFactory.create(help="see field(x)")

        result = self.filters.field_definition(ClassFactory.create(), attr, None)

        self.assertIn("see field(x)", result)
