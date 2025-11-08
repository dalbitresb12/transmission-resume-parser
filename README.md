# transmission-resume-parser

Transmission `.resume` files parser and generator.

Parsing and encoding is done via the [bencode.py](https://pypi.org/project/bencode.py/) package.

Description for documented fields taken from [Transmission-Resume-Files.md](https://github.com/transmission/transmission/blob/main/docs/Transmission-Resume-Files.md).

## To Do

- [X] Parsing from bytes to Pydantic model
  - [X] Simple types (string, int, float)
  - [ ] Complex types (*currently parsed as raw bytes*)
    - [ ] `peers2`
    - [ ] `peers2_6`
    - [ ] `progress.blocks`
    - [ ] `progress.pieces`
  - [X] Nested types with supported base types (list, dict)
- [X] Encoding from Pydantic model to bytes
  - [X] Simple types (string, int, float)
  - [ ] Complex types (*currently encoded as raw bytes*)
    - [ ] `peers2`
    - [ ] `peers2_6`
    - [ ] `progress.blocks`
    - [ ] `progress.pieces`
  - [X] Nested types with supported base types (list, dict)
- [ ] Simpler API and models
  - [ ] Converting integers to bools where appropriate
  - [ ] Converting integers to enums where appropriate
  - [ ] Grouping file data into a simpler API
- [ ] Support for multiple versions of Transmission
  - [ ] ...
  - [X] 4.0.5
  - [ ] ...
- [ ] Support for older non-EOL Python version
- [ ] Unit tests
- [ ] Release pipelines

## License

[MIT](LICENSE)
