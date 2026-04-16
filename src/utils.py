from pathlib import Path


def save_output(text: str, output_path: str = "outputs/tailored_resume.txt"):
    Path("outputs").mkdir(exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)
    return output_path