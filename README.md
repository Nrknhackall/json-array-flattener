# JSON Array Flattener

Convert a top-level JSON array into JSON Lines, writing one compact JSON value per line. Objects, nested arrays, and scalar values are retained as individual records. The tool uses only the Python standard library.

## Requirements

- Python 3.11 or later
- No dependencies or network access

## Usage

```powershell
py json_array_flattener.py input.json output.jsonl
Get-Content input.json -Raw | py json_array_flattener.py - -
```

Input is UTF-8 (a BOM is accepted). Invalid JSON and non-array roots return exit code `2`. A file input and output must be different paths. Output files are written only after the full input has parsed and serialized successfully. Empty arrays produce an empty output file.

## Tests

```powershell
py -3.12 -m unittest discover -s tests -v
py -3.11 -m unittest discover -s tests -v
```
