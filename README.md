# ToyParse - NLP Project

A context-free grammar parser using Python and NLTK.

## Setup
pip install -r requirements.txt

Download NLTK resources:
python -m nltk.downloader punkt_tab averaged_perceptron_tagger_eng

## Run
python main.py

## Development Evaluation
python evaluate.py

## Results
Baseline: 45%
VP-only: 80%
Improved: 100%
Final Test: 85% (17/20)

Metric: Parse Count Accuracy.
The final test is preserved and not rerun.

## Limitations
Limited grammar coverage and POS tagging errors.
Tree candidates require independent gold-tree verification.
Diagnostic error classifications are preliminary.
