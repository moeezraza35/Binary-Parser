# Binary Parser

A versatile Python tool that allows you to convert any binary file to hexadecimal representation and back. This tool is useful for analyzing binary files, understanding file formats, and making controlled modifications to binary data.

## Features

- **Binary to Hex Conversion**: Convert any binary file to a readable hexadecimal format
- **Hex to Binary Conversion**: Convert modified hexadecimal data back to binary
- **Configurable Output Format**: Customize how the hexadecimal data is formatted
- **Command-line Interface**: Easy to use CLI with intuitive arguments
- **Support for Any File Type**: Works with any binary file (images, executables, documents, etc.)

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/moeezraza35/Binary-Parser
   cd binary-parser
   ```

2. No additional dependencies required - uses Python standard library only!

## Usage

The tool provides two main operations: decode (binary to hex) and encode (hex to binary).

### Command-line Arguments

- `-D` or `--decode`: Convert a binary file to hexadecimal representation
- `-E` or `--encode`: Convert hexadecimal representation back to binary
- `-h` or `--help`: Show help message and usage information

### Examples

1. **Converting a binary file to hex:**
   ```bash
   python main.py input.bin --decode
   ```
   This will create a text file (default: `decoded.txt`) containing the hexadecimal representation.

2. **Converting hex back to binary:**
   ```bash
   python main.py output.bin --encode
   ```
   This will read the hexadecimal data from `decoded.txt` and create a new binary file.

## Configuration

The tool can be configured through `settings.json`:

```json
{
  "format": "0x{} ",
  "output": "./decoded.txt"
}
```

- `format`: Defines how each byte is formatted (default: "0x{} ")
- `output`: Specifies the path for the intermediate hexadecimal file

## Example Output

When decoding a simple text file containing "A" with CRLF line ending:
```
0x41 0x0d 0x0a
```
Where:
- `41`: ASCII hexadecimal for character 'A'
- `0d`: Carriage Return (CR)
- `0a`: Line Feed (LF)

## Technical Details

- Uses Python's built-in `bytes` and `hex` functions for binary operations
- Implements regex pattern matching for valid hexadecimal format verification
- Supports both CRLF and LF line endings
- Handles files in binary mode for accurate data processing

## Error Handling

The tool includes error checking for:
- Invalid command-line arguments
- Incorrect hexadecimal format in encode mode
- File read/write operations
- Simultaneous decode/encode operations

## Contributing

Feel free to open issues or submit pull requests for any improvements or bug fixes.