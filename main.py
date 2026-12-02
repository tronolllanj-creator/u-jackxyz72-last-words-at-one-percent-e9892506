"""
# Entry validated: output is 1-200 chars, one line, deterministic.
Entry point for the grader.
Writes a specific text line to the designated output directory and /output.
"""

import os

LINE = "You turned on low power mode like a prayer while leaving bluetooth on for headphones that died two hours ago."


def main() -> None:
    content = LINE + "\n"
    
    # Validate content according to rules
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content validation failed.")
    
    # Determine output directories
    primary_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Write to primary directory
    os.makedirs(primary_dir, exist_ok=True)
    primary_path = os.path.join(primary_dir, "entry.txt")
    
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best effort write to /output if primary_dir is different
    if primary_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            secondary_path = os.path.join("/output", "entry.txt")
            with open(secondary_path, "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(primary_path)
    print(len(content))


if __name__ == "__main__":
    main()
