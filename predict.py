import torch
import argparse
from model import load_tokenizer, load_model
from detector import get_sampling_discrepancy_analytic

THRESHOLD  = 1.9072
MODEL_NAME = "EleutherAI/gpt-neo-2.7B"
CACHE_DIR  = "../cache"


def predict(text: str) -> None:

    if len(text.strip().split()) < 20:
        print("Error: please provide at least 20 words.")
        return

    print("Loading model...")
    tokenizer = load_tokenizer(MODEL_NAME, cache_dir=CACHE_DIR)
    model     = load_model(MODEL_NAME, device="cuda", cache_dir=CACHE_DIR)
    model.eval()
    print("Model loaded.\n")

    tokenized = tokenizer(
        text,
        return_tensors="pt",
        padding=True,
        return_token_type_ids=False,
    ).to(next(model.parameters()).device)

    labels = tokenized.input_ids[:, 1:]

    with torch.no_grad():
        logits = model(**tokenized).logits[:, :-1]

    z = get_sampling_discrepancy_analytic(logits, logits, labels)

    label      = "AI Generated"   if z > THRESHOLD else "Human Written"
    confidence = "High" if abs(z - THRESHOLD) > 1.0 else "Low"

    print(f"Result:     {label}")
    print(f"Z-Score:    {round(z, 4)}")
    print(f"Confidence: {confidence}")
    print(f"Threshold:  {THRESHOLD}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", type=str, required=True, help="Text to classify")
    args = parser.parse_args()
    predict(args.text)