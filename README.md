# FAQ Chatbot

A Python desktop FAQ chatbot with a Tkinter interface. It compares a user's question with a predefined set of frequently asked questions and returns the closest matching answer.

## Visual workflow

```mermaid
flowchart TD
    A["User enters a question"] --> B["Text preprocessing"]
    B --> C["Compare with predefined FAQs"]
    C --> D["Select closest matching question"]
    D --> E["Show matched answer and similarity-style score"]
    F["Predefined FAQ knowledge base"] --> C
```

## Features

- Desktop chat interface built with Tkinter.
- Predefined FAQ knowledge base.
- Text normalization and similarity-based question matching.
- Displays a match/confidence-style score to help interpret the selected answer.

## Technology

- Python
- Tkinter (standard-library GUI)
- `difflib` for string similarity
- Regular expressions and basic text preprocessing

## Run locally

1. Install Python 3.8 or later.
2. Clone this repository and open the project directory.
3. Run:

```bash
python chatbot_faq.py
```

Tkinter and `difflib` are part of the Python standard library, so they do not normally need separate pip installation.

## Repository contents

- `chatbot_faq.py` — chatbot application
- `requirements.txt` — dependency file
- `QUICK_START.md` — additional setup notes

## Limitations

This is a rule/similarity-based FAQ prototype, not a generative AI chatbot and not a trained language model. Its answers are limited to the questions and responses defined in its knowledge base.
