import torch
from core.model import load_tokenizer, load_model
from core.detector import get_sampling_discrepancy_analytic

# threshold from ROC curve (Youden's J) on XSum experiment
# TPR=0.924, FPR=0.038 at this value
THRESHOLD = 1.9072

MODEL_NAME = "EleutherAI/gpt-neo-2.7B"
CACHE_DIR  = "../cache"

# loaded once at startup, reused for every request
tokenizer = None
model     = None


def load():
    """Call once when server starts."""
    global tokenizer, model
    tokenizer = load_tokenizer(MODEL_NAME, cache_dir=CACHE_DIR)
    model     = load_model(MODEL_NAME, device="cuda", cache_dir=CACHE_DIR)
    model.eval()


def score(text: str) -> dict:
    """Takes raw string. Returns z_score, label, confidence."""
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

    label      = "AI Generated" if z > THRESHOLD else "Human Written"
    confidence = "High" if abs(z - THRESHOLD) > 1.0 else "Low"

    return {
        "z_score":    round(z, 4),
        "label":      label,
        "confidence": confidence,
        "threshold":  THRESHOLD,
    }