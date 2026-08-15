
# AI Text Detector — Zero-Shot Statistical Detection

A zero-shot AI-generated text detector built on the statistical properties of language model distributions. No training data. No fine-tuning. Generalises across models and domains.

## Core Idea

LLMs generate text by sampling from their own probability distributions — so AI-generated text consistently sits in high-probability regions of the model's distribution. Human text wanders into lower-probability, more individual territory.

This detector exploits that gap. For each token position, it measures how far the actual token sits above the model's typical output using a z-score, then averages across the passage to produce a single detection score.

One forward pass. No external models. No perturbations.

## Method

- Run text through a language model once to get conditional distributions at every token position
- At each position, compute the expected log-probability and variance under the model's own distribution
- Compute a z-score: how far does the actual token sit above typical?
- Average z-scores across all positions → final detection score
- Evaluate using AUROC — threshold-independent, class-imbalance robust

## Stack

- Python, PyTorch, HuggingFace Transformers
- Scoring model: GPT-Neo-2.7B
- Hardware: Kaggle free-tier T4 GPU

## Structure

**Pipeline:**
1. `data_builder.py` — loads XSum dataset, generates AI continuations using GPT-Neo-2.7B, saves 500 human/AI pairs to JSON
2. `detector.py` — scores every text pair using analytic discrepancy, computes AUROC
3. `metrics.py` — computes AUROC and PR-AUC from predicted scores
4. `predict.py` — takes any raw text input, returns AI/Human classification


## Results

Evaluated on human vs AI-generated text across news, Wikipedia, and story writing domains.

## Some resources i went through and found interesting

1) tokens & tokenizers: https://www.youtube.com/watch?v=nKSk_TiR8YA

