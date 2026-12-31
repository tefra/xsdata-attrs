## 27.1 (2027-01-01)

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

## 24.5 (2024-05-08)

- Bump xsdata minimum version v24.5

## 24.3 (2024-03-10)

- Add missing parser/serializer shortcuts
- General project maintenance

## 23.8 (2023-08-12)

- Removed python 3.6 and 3.7 support
- Added official support for 3.11 and 3.12
- Set xsdata minimum version v23.5

## 21.11 (2021-11-02)

- Fixed dataclass.unsafe_hash mapping to attrs.hash property
  [#7](https://github.com/tefra/xsdata-attrs/issues/7)

## 21.8 (2021-08-03)

- Initial Release
