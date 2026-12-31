# xsdata-attrs: attrs classes for your XML

[![Tests](https://github.com/tefra/xsdata-attrs/workflows/tests/badge.svg)](https://github.com/tefra/xsdata-attrs/actions)
[![Coverage](https://codecov.io/gh/tefra/xsdata-attrs/branch/main/graph/badge.svg)](https://codecov.io/gh/tefra/xsdata-attrs)
[![PyPI](https://img.shields.io/pypi/v/xsdata-attrs.svg)](https://pypi.org/project/xsdata-attrs/)
[![Python versions](https://img.shields.io/pypi/pyversions/xsdata-attrs.svg)](https://pypi.org/project/xsdata-attrs/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/tefra/xsdata-attrs/blob/main/LICENSE)

Generate [attrs](https://www.attrs.org/) classes from XML schemas, and read and write
XML and JSON with them.

This is a plugin for [xsdata](https://github.com/tefra/xsdata). It also generates the
classes from WSDL and DTD files, or from your XML and JSON documents.

## Getting started

Install the plugin and generate the classes of a schema, from a file or a URL:

```console
$ pip install "xsdata-attrs[cli,lxml]"
$ xsdata generate https://raw.githubusercontent.com/tefra/xsdata/main/tests/fixtures/xsd/books/schema.xsd --package books --output attrs
```

You get attrs classes, shortened here:

```python
@define(slots=False, kw_only=True)
class BookForm:
    author: str = field(...)
    title: str = field(...)
    genre: str = field(...)
    price: float = field(...)
    pub_date: XmlDate = field(...)
    review: str = field(...)
    id: str | None = field(...)
    lang: str = field(...)
```

Read a document, change it and write it again:

```python
from books import Books
from xsdata_attrs.bindings import XmlParser, XmlSerializer

xml = """
<b:books xmlns:b="urn:books">
  <book id="bk001">
    <author>Hightower, Kim</author>
    <title>The First Book</title>
    <genre>Fiction</genre>
    <price>44.95</price>
    <pub_date>2000-10-01</pub_date>
    <review>An amazing story of nothing.</review>
  </book>
</b:books>"""

books = XmlParser().from_string(xml.strip(), Books)
print(books.book[0].title, books.book[0].price)
# The First Book 44.95

books.book[0].price = 39.95
print(XmlSerializer().render(books, ns_map={"b": "urn:books"}))
```

## Next steps

- [All the ways to generate classes](https://xsdata.readthedocs.io/en/latest/codegen/intro/),
  and the
  [options for the generated code](https://xsdata.readthedocs.io/en/latest/codegen/config/)
- [Parsers, serializers and the SOAP client](https://xsdata-attrs.readthedocs.io/en/latest/bindings/)
- [What is different from the attrs defaults](https://xsdata-attrs.readthedocs.io/en/latest/codegen/#differences-from-attrs-defaults)
- [Convert XML to JSON](https://xsdata.readthedocs.io/en/latest/guides/xml_to_json/) and
  [other guides](https://xsdata.readthedocs.io/en/latest/guides/model_methods/)

## Tested with real standards

Every commit is checked against the
[W3C XML Schema 1.1 test suite](https://github.com/tefra/xsdata-w3c-tests) and against
[real-world standards](https://xsdata.readthedocs.io/en/latest/samples/) like NeTEx,
SIRI, UBL, HL7 CDA, AUTOSAR and BPMN.

## Changelog: 27.1 (2027-01-01)

**Breaking changes**

- Drop support for Python < 3.11, and require xsdata 26.11 and attrs 22.2
  ([#23](https://github.com/tefra/xsdata-attrs/pull/23))
- Generate models with the next-gen attrs API, `@define` and `field`, instead of
  `@attr.s` and `attr.ib` ([#23](https://github.com/tefra/xsdata-attrs/pull/23))

**Features**

- Add the `TreeSerializer` shortcut
  ([#23](https://github.com/tefra/xsdata-attrs/pull/23))
- Add the configs, `AnyElement` and `DerivedElement` to `xsdata_attrs.bindings`
  ([#29](https://github.com/tefra/xsdata-attrs/pull/29))

**Fixes**

- Fix circular import when importing `xsdata_attrs.compat` first
  ([#23](https://github.com/tefra/xsdata-attrs/pull/23))
- Keep the data of models generated with `--slots` when a document uses `xsi:type`,
  needs attrs 25.4 ([#27](https://github.com/tefra/xsdata-attrs/pull/27))
- Rename classes named `define`, they hid the decorator
  ([#28](https://github.com/tefra/xsdata-attrs/pull/28))

**Performance**

- Speed up the fields lookup of inherited models
  ([#23](https://github.com/tefra/xsdata-attrs/pull/23))
