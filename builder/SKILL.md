# Persona Builder — OpenClaw Skill

## Description

AI-guided persona creation for the Persona Engine. Walks the user through building a custom persona step by step, then generates all the files.

## Triggers

- `/persona create`
- `/persona build`
- "build a persona"
- "create a persona"
- "new persona"

## How It Works

1. Load `builder/questions.yaml` for the question flow
2. Ask one question at a time — wait for the user's answer before continuing
3. After all questions, show a summary and ask for confirmation
4. Run `builder/generate.py` with the collected answers to create the persona folder
5. Confirm creation and suggest testing the trigger word

## Instructions for the AI

When this skill is triggered:

### Step 1: Welcome
Say something like:
> "Let's build a new persona! I'll ask you a few questions, and at the end I'll create all the files. Ready?"

### Step 2: Ask Questions
Follow the steps in `questions.yaml` in order. For each step:
- Ask the main question
- Wait for the answer
- If there's a `follow_up`, ask that too
- Skip optional steps if the user says "skip" or "none"

### Step 3: Review
Show a summary of everything collected:
- Name & ID
- Description
- Voice/Tone
- Triggers
- Context (brief)
- Tools
- Recurring tasks
- Boundaries & isolation level
- Model

Ask: "Does this look right? Want to change anything?"

### Step 4: Generate
Save the answers to a temporary YAML file and run:
```bash
python3 builder/generate.py --answers /tmp/persona-answers.yaml --output personas/
```

### Step 5: Confirm
Tell the user:
- Where the files were created
- How to test it (say the trigger word!)
- How to edit the files later

## Files

- `questions.yaml` — The question bank
- `GUIDE.md` — Standalone guide for any AI (no OpenClaw needed)
- `generate.py` — Python script that creates the persona folder from answers
