# AI-Augmented Workflow

## Objective
Learn to use an AI coding assistant responsibly by building a simple
conversational agent while transparently logging every AI contribution
in `Contribution_Log.md`.

## Tools Used
- Visual Studio Code
- Git / GitHub
- Python 3.12+
- GitHub Copilot (AI coding assistant)

## AI Tool Used
GitHub Copilot — used for in-editor code suggestions while extending
`agent.py`. See `Contribution_Log.md` for a full record of prompts,
suggestions, and whether each was accepted and/or modified.

## How to Run
```bash
python agent.py
```
Type messages at the `You:` prompt. Type `bye` to exit.

## Features
- Rule-based responses to greetings and simple questions
- Clean exit command
- Easily extendable `get_response()` function for new intents

## Project Structure
```
AI_Augmented_Workflow/
├── agent.py
├── README.md
├── Contribution_Log.md
├── .gitignore
└── screenshots/
    ├── setup.png
    ├── copilot.png
    └── output.png
```

## Screenshots
_Add screenshots here of: Copilot installed, Copilot suggesting code,
the chatbot running in VS Code, your git commit history, and your
GitHub repository._
