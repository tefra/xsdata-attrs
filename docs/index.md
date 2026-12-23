--8<-- "./README.md:3"

## Why attrs?

[attrs](https://www.attrs.org) is the original library for Python classes without
boilerplate, and it offers things the standard dataclasses don't, like validators and
converters. The plugin generates models with `attrs.define` and `attrs.field`, and binds
them to XML and JSON documents.

It's so similar to dataclasses that it's also the perfect candidate to test the xsdata
plugin hooks.
