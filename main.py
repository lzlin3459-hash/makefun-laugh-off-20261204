from pathlib import Path


if __name__ == "__main__":
    joke = "My dog stopped barking at the robot vacuum. Now he lays a trail of kibble to the basement stairs."
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(joke, encoding="utf-8")
