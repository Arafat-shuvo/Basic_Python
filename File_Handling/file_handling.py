# Writing to and reading from a text file
from pathlib import Path

file_path = Path(__file__).with_name("sample.txt")

file_path.write_text("Hello from Python!\nFile handling is useful.", encoding="utf-8")
content = file_path.read_text(encoding="utf-8")

print(content)
