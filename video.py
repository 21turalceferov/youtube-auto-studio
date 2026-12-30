from pathlib import Path

def create_video(topic):
    output = Path("output")
    output.mkdir(exist_ok=True)

    script = f"Did you know? Today's topic: {topic}"
    (output / "script.txt").write_text(
        script, encoding="utf-8"
    )

    print("Script created:", script)

if __name__ == "__main__":
    create_video("Mysterious facts about space")
