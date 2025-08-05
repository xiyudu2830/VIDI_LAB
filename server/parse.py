import re

file_path = "/Users/sheshouzuorain/Downloads/Integration Team Meeting_otter_ai.txt"
with open(file_path, "r", encoding="utf-8") as file:
    text = file.read()

pattern = r"Speaker 1\s+(.*?)(?=\n\n\S+|\Z)"
matches = re.findall(pattern, text, re.DOTALL)

output_path = "/Users/sheshouzuorain/Downloads/speaker1_statements.txt"
with open(output_path, "w", encoding="utf-8") as output_file:
    for match in matches:
        output_file.write(match.strip() + "\n\n")

print(f"Successfully saved as {output_path}")
