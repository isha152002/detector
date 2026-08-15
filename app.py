import torch
import gradio as gr
from core.model import load_tokenizer, load_model
from core.detector import get_sampling_discrepancy_analytic

THRESHOLD  = 1.9072
MODEL_NAME = "EleutherAI/gpt-neo-2.7B"

print("Loading model...")
tokenizer = load_tokenizer(MODEL_NAME)
model     = load_model(MODEL_NAME, device="cuda")
model.eval()
print("Model loaded.")


def detect(text: str) -> str:
    if not text or len(text.strip().split()) < 20:
        return "Please enter at least 20 words."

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

    return (
        f"Result:     {label}\n"
        f"Z-Score:    {round(z, 4)}\n"
        f"Confidence: {confidence}\n"
        f"Threshold:  {THRESHOLD}"
    )


demo = gr.Interface(
    fn=detect,
    inputs=gr.Textbox(
        lines=8,
        placeholder="Paste your text here (minimum 20 words)...",
        label="Input Text"
    ),
    outputs=gr.Textbox(label="Result"),
    title="Zero-Shot AI Text Detector",
    description="Detects whether text was written by a human or an AI using zero-shot statistical inference. No training data required.",
)

demo.launch()