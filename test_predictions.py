"""Run a local inference smoke check without loading TensorFlow on import."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def samples(root, labels):
    for label in labels:
        folder = root / label
        for file in sorted(folder.glob("*")):
            if file.is_file() and file.suffix.lower() in {".jpg", ".jpeg", ".png"}:
                yield label, file
                break


def main():
    data = ROOT / "data" / "processed"
    names = data / "class_names.json"
    if not names.is_file():
        raise SystemExit("Run the data preparation notebook first (class_names.json missing).")
    labels = json.loads(names.read_text(encoding="utf-8"))
    examples = list(samples(data / "test", labels))
    if not examples:
        raise SystemExit("No test images found under data/processed/test.")
    from src.model_loader import load_best_model
    from src.preprocessing import preprocess_image

    model, path = load_best_model(ROOT)
    if model is None:
        raise SystemExit("Train a model first. Expected a .keras file under models/.")
    print(f"Model: {path.name}")
    for label, file in examples:
        scores = model.predict(preprocess_image(file, (160, 160)), verbose=0)[0]
        if len(scores) != len(labels):
            raise SystemExit("Model outputs and class_names.json disagree.")
        index = int(scores.argmax())
        print(f"{label:55s} -> {labels[index]:55s} {scores[index]:.2%}")


if __name__ == "__main__":
    main()
