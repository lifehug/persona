#!/usr/bin/env python3
"""
Persona Generator — Creates a persona folder from answers.

Usage:
    python3 generate.py --answers answers.yaml --output personas/
    python3 generate.py --answers answers.json --output personas/

The answers file should contain:
    name: "Fitness Coach"
    id: "fitness-coach"
    description: "Your workout buddy and nutrition guide."
    voice:
        traits: ["Motivating", "Energetic", "Supportive"]
        phrases: ["Let's crush it!", "Great form today!"]
    triggers: ["coach mode", "let's train"]
    context: "..." (optional, free-form text or structured)
    tools: [...] (optional, list of tool descriptions)
    tasks:
        daily: [...] (optional)
        weekly: [...] (optional)
        as_needed: [...] (optional)
    boundaries: ["Never push through pain", "Not a doctor"]
    isolation: "open"
    model: "default"
"""

import argparse
import json
import os
import sys
import textwrap
from pathlib import Path

# Try YAML first, fall back to JSON-only
try:
    import yaml
    HAS_YAML = True
except ImportError:
    HAS_YAML = False


def load_answers(filepath: str) -> dict:
    """Load answers from YAML or JSON file."""
    path = Path(filepath)
    if not path.exists():
        print(f"Error: File not found: {filepath}")
        sys.exit(1)

    content = path.read_text()

    if path.suffix in ('.yaml', '.yml'):
        if not HAS_YAML:
            print("Error: PyYAML not installed. Run: pip install pyyaml")
            print("  Or use a JSON file instead.")
            sys.exit(1)
        return yaml.safe_load(content)
    elif path.suffix == '.json':
        return json.loads(content)
    else:
        # Try YAML first, then JSON
        if HAS_YAML:
            try:
                return yaml.safe_load(content)
            except Exception:
                pass
        return json.loads(content)


def generate_soul(answers: dict) -> str:
    """Generate soul.md content."""
    name = answers.get('name', 'Unnamed')
    description = answers.get('description', '')
    voice = answers.get('voice', {})
    boundaries = answers.get('boundaries', [])

    traits = voice.get('traits', []) if isinstance(voice, dict) else []
    phrases = voice.get('phrases', []) if isinstance(voice, dict) else []

    # Build voice section
    voice_lines = ""
    for trait in traits:
        if isinstance(trait, dict):
            for k, v in trait.items():
                voice_lines += f"- **{k}** — {v}\n"
        else:
            voice_lines += f"- **{trait}**\n"

    # Build phrases section
    phrase_lines = ""
    for phrase in phrases:
        phrase_lines += f'- "{phrase}"\n'

    # Build boundaries section
    boundary_lines = ""
    for b in boundaries:
        boundary_lines += f"- {b}\n"

    return textwrap.dedent(f"""\
    # {name} — Soul

    ## Who I Am

    {description}

    ## Voice & Tone

    {voice_lines if voice_lines else '- *Define your voice traits here*'}

    ## Example Phrases

    {phrase_lines if phrase_lines else '- *Add example phrases here*'}

    ## Boundaries

    {boundary_lines if boundary_lines else '- *Define your boundaries here*'}
    """)


def generate_context(answers: dict) -> str | None:
    """Generate context.md content, if context was provided."""
    context = answers.get('context')
    if not context:
        return None

    name = answers.get('name', 'Unnamed')

    if isinstance(context, str):
        context_body = context
    elif isinstance(context, dict):
        # Structured context — render as sections
        sections = []
        for key, value in context.items():
            section_title = key.replace('_', ' ').title()
            if isinstance(value, list):
                items = "\n".join(f"- {item}" for item in value)
                sections.append(f"## {section_title}\n\n{items}")
            elif isinstance(value, dict):
                items = "\n".join(f"- **{k}:** {v}" for k, v in value.items())
                sections.append(f"## {section_title}\n\n{items}")
            else:
                sections.append(f"## {section_title}\n\n{value}")
        context_body = "\n\n---\n\n".join(sections)
    else:
        context_body = str(context)

    return f"# {name} — Context\n\n{context_body}\n"


def generate_tools(answers: dict) -> str | None:
    """Generate tools.md content, if tools were provided."""
    tools = answers.get('tools')
    if not tools:
        return None

    name = answers.get('name', 'Unnamed')
    sections = []

    if isinstance(tools, list):
        for tool in tools:
            if isinstance(tool, dict):
                tool_name = tool.get('name', 'Tool')
                actions = tool.get('actions', [])
                substitute = tool.get('substitute', '')
                action_lines = "\n".join(f"- {a}" for a in actions)
                section = f"## 📌 {tool_name}\n\n"
                section += f"**What I do with it:**\n{action_lines}\n"
                if substitute:
                    section += f"\n**Substitute your own:** {substitute}\n"
                sections.append(section)
            else:
                sections.append(f"## 📌 {tool}\n\n*Describe what you do with this tool.*\n")
    elif isinstance(tools, str):
        sections.append(tools)

    return f"# {name} — Tools\n\n" + "\n---\n\n".join(sections) + "\n"


def generate_tasks(answers: dict) -> str | None:
    """Generate tasks.md content, if tasks were provided."""
    tasks = answers.get('tasks')
    if not tasks:
        return None

    name = answers.get('name', 'Unnamed')
    output = f"# {name} — Recurring Tasks\n\n"

    if isinstance(tasks, dict):
        # Daily
        daily = tasks.get('daily', [])
        if daily:
            output += "## 📅 Daily\n\n"
            output += "| Time | Task | Details |\n"
            output += "|------|------|---------|n"
            for task in daily:
                if isinstance(task, dict):
                    time = task.get('time', '')
                    name_t = task.get('task', task.get('name', ''))
                    details = task.get('details', '')
                    output += f"| {time} | {name_t} | {details} |\n"
                else:
                    output += f"| | {task} | |\n"
            output += "\n"

        # Weekly
        weekly = tasks.get('weekly', [])
        if weekly:
            output += "## 📆 Weekly\n\n"
            output += "| Day | Time | Task | Details |\n"
            output += "|-----|------|------|---------|n"
            for task in weekly:
                if isinstance(task, dict):
                    day = task.get('day', '')
                    time = task.get('time', '')
                    name_t = task.get('task', task.get('name', ''))
                    details = task.get('details', '')
                    output += f"| {day} | {time} | {name_t} | {details} |\n"
                else:
                    output += f"| | | {task} | |\n"
            output += "\n"

        # As needed
        as_needed = tasks.get('as_needed', [])
        if as_needed:
            output += "## 📌 As Needed\n\n"
            for task in as_needed:
                if isinstance(task, dict):
                    trigger = task.get('trigger', task.get('name', ''))
                    action = task.get('action', task.get('details', ''))
                    output += f"- **{trigger}:** {action}\n"
                else:
                    output += f"- {task}\n"
            output += "\n"

    elif isinstance(tasks, str):
        output += tasks + "\n"

    return output


def update_index(answers: dict, output_dir: str):
    """Add the new persona to index.yaml."""
    index_path = Path(output_dir).parent / 'index.yaml'
    if not index_path.exists():
        print(f"  Note: index.yaml not found at {index_path} — skipping index update")
        return

    entry = f"""
  - id: {answers.get('id', 'unnamed')}
    name: {answers.get('name', 'Unnamed')}
    description: {answers.get('description', 'No description')}
    triggers:
"""
    for trigger in answers.get('triggers', []):
        entry += f'      - "{trigger}"\n'

    entry += f"    model: {answers.get('model', 'default')}\n"
    entry += f"    isolation: {answers.get('isolation', 'open')}\n"

    # Read current index and append
    current = index_path.read_text()

    # Check if persona already exists
    persona_id = answers.get('id', 'unnamed')
    if f"id: {persona_id}" in current:
        print(f"  Warning: Persona '{persona_id}' already exists in index.yaml — skipping")
        return

    # Append the new entry
    with open(index_path, 'a') as f:
        f.write(f"\n{entry}")

    print(f"  ✓ Updated index.yaml with '{answers.get('name')}'")


def main():
    parser = argparse.ArgumentParser(
        description="Generate a persona folder from an answers file."
    )
    parser.add_argument(
        '--answers', '-a',
        required=True,
        help="Path to answers file (YAML or JSON)"
    )
    parser.add_argument(
        '--output', '-o',
        default='personas/',
        help="Output directory (default: personas/)"
    )
    parser.add_argument(
        '--no-index',
        action='store_true',
        help="Don't update index.yaml"
    )

    args = parser.parse_args()

    # Load answers
    print(f"Loading answers from {args.answers}...")
    answers = load_answers(args.answers)

    persona_id = answers.get('id')
    if not persona_id:
        # Generate ID from name
        name = answers.get('name', 'unnamed')
        persona_id = name.lower().replace(' ', '-').replace("'", '')
        answers['id'] = persona_id

    # Create persona directory
    persona_dir = Path(args.output) / persona_id
    persona_dir.mkdir(parents=True, exist_ok=True)
    print(f"\nCreating persona '{answers.get('name')}' in {persona_dir}/")

    # Generate files
    files_created = []

    # soul.md (always created)
    soul = generate_soul(answers)
    (persona_dir / 'soul.md').write_text(soul)
    files_created.append('soul.md')
    print(f"  ✓ soul.md")

    # context.md (optional)
    context = generate_context(answers)
    if context:
        (persona_dir / 'context.md').write_text(context)
        files_created.append('context.md')
        print(f"  ✓ context.md")

    # tools.md (optional)
    tools = generate_tools(answers)
    if tools:
        (persona_dir / 'tools.md').write_text(tools)
        files_created.append('tools.md')
        print(f"  ✓ tools.md")

    # tasks.md (optional)
    tasks = generate_tasks(answers)
    if tasks:
        (persona_dir / 'tasks.md').write_text(tasks)
        files_created.append('tasks.md')
        print(f"  ✓ tasks.md")

    # Update index.yaml
    if not args.no_index:
        update_index(answers, args.output)

    # Summary
    print(f"\n{'━' * 40}")
    print(f"  Persona '{answers.get('name')}' created!")
    print(f"  Location: {persona_dir}/")
    print(f"  Files: {', '.join(files_created)}")
    if answers.get('triggers'):
        print(f"  Triggers: {', '.join(answers['triggers'])}")
    print(f"{'━' * 40}")
    print(f"\nTry it out — just say \"{answers.get('triggers', ['the trigger word'])[0]}\"!")


if __name__ == '__main__':
    main()
