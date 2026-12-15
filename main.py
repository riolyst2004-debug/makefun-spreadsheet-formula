from pathlib import Path

print(Path(__file__).with_name("answer.md").read_text(encoding="utf-8").strip())
