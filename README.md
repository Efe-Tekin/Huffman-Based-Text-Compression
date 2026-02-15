# Huffman-Based-Text-Compression

This repository contains a Python implementation of the **Huffman Coding** algorithm, a lossless data compression technique. The project is designed to compress text files into a binary format and decompress them back to their original state while maintaining 100% data integrity.

## Project Structure

* **`Compressor.py`**: The main script to compress `input.txt`. It reads the source file, generates character frequencies, and outputs a compressed `.bin` file.
* **`Decompressor.py`**: Handles the reverse process. It reads the binary file, reconstructs the Huffman tree, and restores the original text.
* **`Huffmancode.py`**: Contains the core logic for calculating character frequencies and converting text into a bitstream with proper padding.
* **`Tree.py`**: Implements the `TreeNode` class and the logic for building the Huffman Tree using a priority queue (min-heap).

## How It Works

The compression process follows these technical steps:

1. **Frequency Mapping**: Counts every character in the source text.
2. **Tree Construction**: Builds a binary tree where the most frequent characters have the shortest paths (prefix codes).
3. **Bit Packing**: Converts the text into bits, adds necessary padding to form complete bytes, and stores the padding length in a 1-byte header.
4. **Serialization**: Uses `pickle` to store the frequency map inside the compressed file so the tree can be perfectly reconstructed during decompression.

## Usage

### 1. Prepare your input

Create a file named `input.txt` in the root directory and paste the text you want to compress.

### 2. Compress

Run the compressor script:

```bash
python Compressor.py

```

This will generate `compressed_output.bin`.

### 3. Decompress

Run the decompressor script:

```bash
python Decompressor.py

```

This will create `decompressed_output.txt` and print a size comparison (original vs. compressed) to the terminal.

## Technical Features

* **Lossless Compression**: Includes a built-in verification step that compares the original and decompressed text.
* **Dynamic Tree Building**: The tree is built uniquely for every file to optimize the compression ratio based on specific character distribution.
* **Binary Handling**: Uses Python's `bytearray` to efficiently manage and write raw bits to disk.