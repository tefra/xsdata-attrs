---
title: Generate attrs classes from XML schemas
description:
  Generate attrs classes from XSD, WSDL, DTD, XML or JSON files with xsdata, and use
  them to read and write XML and JSON.
---

--8<-- "./README.md"

## Why attrs?

[attrs](https://www.attrs.org) is the original library for Python classes without
boilerplate, and it offers things the standard dataclasses don't, like validators and
converters. The plugin generates models with `attrs.define` and `attrs.field`, and binds
them to XML and JSON documents.
