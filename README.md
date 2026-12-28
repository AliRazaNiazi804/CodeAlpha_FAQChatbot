# FAQ Chatbot

A Python desktop FAQ chatbot with a Tkinter interface. It compares a user's question with a predefined set of frequently asked questions and returns the closest matching answer.

## UI / UX preview

![FAQ Chatbot desktop UI preview](assets/faq-chatbot-ui-preview.svg)

*Conceptual desktop UI preview based on the Tkinter chat window and controls in the source code. The example conversation is illustrative.*

## Visual workflow

![FAQ Chatbot workflow](assets/faq-chatbot-workflow.svg)

*Workflow diagram showing the predefined FAQ matching process. This is a similarity-based prototype, not a generative AI model.*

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
- `assets/faq-chatbot-workflow.svg` — workflow diagram
- `assets/faq-chatbot-ui-preview.svg` — conceptual UI preview

## Limitations

This is a rule/similarity-based FAQ prototype, not a generative AI chatbot and not a trained language model. Its answers are limited to the questions and responses defined in its knowledge base.
