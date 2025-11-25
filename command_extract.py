import os
import re

def header_regex_for(cmd: str) -> re.Pattern:
    # Match lines like "---- show running-config ----" (flexible dashes/whitespace).
    return re.compile(rf"^\s*-+\s*{re.escape(cmd)}\s*-+\s*$")

ANY_HEADER_RE = re.compile(r"^\s*-+\s*.+?\s*-+\s*$")

def extract_all_blocks(file_path: str, command: str) -> list[list[str]]:
    """
    Extracts all command blocks for a given command from a file.
    Each block is a list of lines.
    """
    cmd_header = header_regex_for(command)
    all_blocks: list[list[str]] = []
    current_block: list[str] = []
    in_block = False

    try:
        with open(file_path, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                if not in_block:
                    if cmd_header.match(line):
                        in_block = True
                        current_block.append(line)
                else:  # We are currently inside a block
                    if ANY_HEADER_RE.match(line):
                        # A new header (either for the same command or a different one)
                        # indicates the end of the current block.
                        all_blocks.append(current_block)
                        current_block = [] # Reset for the next potential block
                        in_block = False   # Assume we are out of a block for now

                        # If the new header matches the target command, start a new block immediately
                        if cmd_header.match(line):
                            in_block = True
                            current_block.append(line)
                    else:
                        current_block.append(line)
            
            # After the loop, if we were still in a block, add the last one
            if in_block and current_block:
                all_blocks.append(current_block)

    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")

    return all_blocks

def main():
    input_path = input("Enter path to the input file: ").strip()
    if not input_path or not os.path.isfile(input_path):
        print("Input file not found or path is empty.")
        return

    # --- MODIFICATION START ---
    commands_input = input('Enter commands separated by commas (e.g., show running-config, show asp drop): ').strip()
    if not commands_input:
        print("No commands provided.")
        return

    # Split the input string by commas and strip whitespace from each command
    commands_list = [cmd.strip() for cmd in commands_input.split(',') if cmd.strip()]
    
    if not commands_list:
        print("No valid commands found after parsing input.")
        return

    # Process each command in the list
    for command in commands_list:
        print(f"\n--- Processing command: '{command}' ---")
        all_blocks = extract_all_blocks(input_path, command)

        if not all_blocks:
            print(f'No command blocks found for: "{command}"')
            continue # Move to the next command in the list

        base_out_name = command.replace(" ", "_").replace("/", "_") # Replace spaces and slashes for filename safety
        
        # Iterate through all found blocks and write each to a unique file
        for i, block in enumerate(all_blocks):
            # Append a number to the filename if there's more than one block
            # or if it's the first of multiple blocks.
            if len(all_blocks) > 1:
                out_name = f"{base_out_name}_{i+1}.txt"
            else:
                out_name = f"{base_out_name}.txt" # No suffix if only one block

            try:
                with open(out_name, "w", encoding="utf-8") as out:
                    out.writelines(block)
                print(f'Wrote block {i+1} for "{command}" to: "{out_name}"')
            except OSError as e:
                print(f"Failed to write output file '{out_name}': {e}")
    # --- MODIFICATION END ---

if __name__ == "__main__":
    main()
