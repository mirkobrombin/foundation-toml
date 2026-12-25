# toml

TOML 1.1 for Foundation programs, reading and changing. A changed document keeps its comments,
blank lines and order.

- `Parse` reads a document. An error tells the line and column.
- `String`, `Integer`, `Float` and `Bool` return the value at a path such as `server.port` or
  `path.0.at`, where a number picks a value of an array.
- `Find`, `Root`, `Field`, `Item` and `Each` walk the values, and `Kind`, `Key` and `Len` describe
  them. `AsString` and its siblings return what a value holds. Dates and times come as the types of
  the `datetime` package.
- `Set` puts a value at a path, written as TOML writes it. `SetString`, `SetInteger` and `SetBool`
  write it for you. Only the bytes of that value change. A new one joins its table.
- `Remove` takes a value or a whole table out. `Text` returns the document, and `New` makes an
  empty one.

A change that would not leave valid TOML is refused and the document stays as it was. Each change
reads the document again, so it suits settings, not bulk data.

## Use

```
dependency toml ^0.1.0 registry foundation
```

```foundation
import toml

fn withPort(settings String, port i64) Result<String, String> {
    const read = toml.Parse(settings) else reason {
        return .Err(reason)
    }
    var document = read
    document.SetInteger("server.port", port) else reason {
        return .Err(reason)
    }
    .Ok(document.Text())
}
```

The tests run all 720 documents of [toml-test](https://github.com/toml-lang/toml-test) for TOML
1.1. `python3 main.py CHECKOUT` in `gen/` packs them.

## License

MIT OR Apache-2.0. The test documents are from toml-test, under the MIT license.
