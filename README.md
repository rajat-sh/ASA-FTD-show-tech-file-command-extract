# Cisco Show-Command Extractor

This script is a specialized parsing utility designed to extract specific command outputs from large Cisco diagnostic files (like `show tech-support` or multiple bundled command captures). It identifies data blocks based on standard "header" formatting and saves them into individual, easy-to-read text files.

---

## 🔍 Overview

When troubleshooting Cisco ASA or FTD devices, you often deal with massive text files containing hundreds of command outputs. Finding and isolating a specific section (like `show running-config`) manually is time-consuming.

This program automates that process by:

1. **Scanning** for header markers (e.g., `---- show inventory ----`).
2. **Extracting** everything between that header and the next command header.
3. **Saving** the results into separate files named after the command used.

---

## ✨ Key Features

* **Multi-Command Support:** Provide a comma-separated list of commands to extract them all in one pass.
* **Header-Aware Parsing:** Uses regular expressions to detect headers with flexible dash counts and whitespace.
* **Intelligent Block Handling:** If a command appears multiple times in a single file, the script automatically saves them as numbered files (e.g., `show_version_1.txt`, `show_version_2.txt`).
* **Sanitized Filenames:** Automatically converts command spaces and slashes into underscores to ensure compatible filenames across all Operating Systems.

---

## 🚀 Usage

1. **Run the script:**
python extractor.py



2. **Provide the Input File:** Enter the path to your source file (e.g., `asa_diagnostics.txt`).
3. **Enter Commands:** Input the commands you want to extract, separated by commas.
* *Example:* `show running-config, show version, show asp drop`


4. **Check Output:** The script will generate `.txt` files in the current directory for every command block found.

---

## 📖 Extraction Logic

The script relies on a specific header format commonly used in automated diagnostic captures:

* **Start Marker:** A line matching `---- <command> ----` (the number of dashes can vary).
* **End Marker:** Any line that matches the pattern of a new header (`---- <any-text> ----`).
* **Character Safety:** The script uses `errors="replace"` when reading files to prevent crashes if the log contains corrupted or non-UTF-8 characters.

---

## 🛠 Technical Details

* **`header_regex_for(cmd)`**: Dynamically builds a regex to find your specific command while ignoring leading/trailing whitespace.
* **`ANY_HEADER_RE`**: A "stop" trigger that prevents a block from accidentally consuming the next command's output.
* **File I/O**: Efficiently reads files line-by-line to minimize memory usage, even when processing very large log files.

---

## 📋 Example

**Input Commands:** `show inventory`
**Source File contains:**

```text
---- show inventory ----
NAME: "Chassis", DESCR: "Cisco ASA 5516-X"
SN: JAD12345678

---- show version ----
...

```

**Resulting File:** `show_inventory.txt` (containing the chassis and SN info).

