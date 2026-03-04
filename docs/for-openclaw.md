# Using Persona Engine with OpenClaw

OpenClaw is the easiest way to use the Persona Engine — it handles routing, model switching, and file loading automatically.

---

## Quick Setup

### 1. Install as a Skill

```bash
# Clone the repo into your skills directory
git clone https://github.com/your-org/persona-engine.git ~/.openclaw/skills/persona-engine
```

Or symlink it:
```bash
ln -s ~/Workspace/persona ~/.openclaw/skills/persona-engine
```

### 2. Add to AGENTS.md

Add a reference in your workspace's `AGENTS.md`:

```markdown
## Persona Engine

Persona definitions live in `~/.openclaw/skills/persona-engine/`.

On startup:
1. Load `config.yaml` for global settings
2. Load `index.yaml` for persona registry
3. Watch for trigger words in messages
4. When triggered, load the persona's soul.md into system context

See personas/ for available personas.
```

### 3. Configure Triggers

OpenClaw can auto-route based on triggers. In your OpenClaw config:

```yaml
# In your bot config
skills:
  persona-engine:
    path: ~/.openclaw/skills/persona-engine
    triggers:
      reset: config.yaml → reset_triggers
      upgrade: config.yaml → upgrade_triggers
      personas: index.yaml → triggers
```

Or handle it manually in your AGENTS.md with trigger tables.

---

## How It Works in OpenClaw

### Message Flow

```
User message → OpenClaw receives it
  → Check reset triggers (from config.yaml)
  → Check upgrade triggers (from config.yaml)
  → Check persona triggers (from index.yaml)
  → Load matching persona files into context
  → AI responds with that persona's voice
```

### File Loading

When a persona activates, OpenClaw loads:

1. **soul.md** → Added to system prompt (defines the AI's identity)
2. **context.md** → Added to context (the persona's knowledge)
3. **tools.md** → Defines which tools are available
4. **tasks.md** → Parsed for scheduled reminders (uses OpenClaw's heartbeat or session scheduling)

### Model Switching

```
"lock in" → OpenClaw switches to planning model (config.yaml → models.planning)
"chill"   → OpenClaw resets to default persona + default model
```

### Recurring Tasks

OpenClaw can execute recurring tasks from `tasks.md` using:

- **Heartbeat checks** — Periodic polls that check if any tasks are due
- **Scheduled sessions** — Spawn sessions at specific times

Example heartbeat integration:
```markdown
## HEARTBEAT.md
- Check persona tasks.md for any due reminders
- If a task is due within 30 minutes, send the reminder
```

---

## Building Personas in OpenClaw

The builder is available as an OpenClaw skill:

```
/persona create     → Start the guided builder
/persona build      → Same thing
"build a persona"   → Natural language trigger
```

The builder follows `builder/SKILL.md` to walk you through creating a new persona interactively.

---

## Context Isolation

OpenClaw respects the isolation level set in `index.yaml`:

| Level | Behavior in OpenClaw |
|-------|---------------------|
| `open` | Full access to workspace files and context |
| `work-safe` | Filters out personal memory files, SOUL.md |
| `hard` | Only loads the persona's own folder — nothing else |

For `hard` isolation, OpenClaw creates a sandboxed context:
- No access to MEMORY.md or personal files
- No access to other personas' contexts
- Only the persona's own soul.md, context.md, tools.md, tasks.md

---

## Tips

- **Keep personas lightweight** — A simple soul.md is often enough
- **Use context.md for changing data** — Schedules, names, preferences that update often
- **Test triggers carefully** — Make sure they don't collide with other commands
- **Use hard isolation for sensitive personas** — Kids, financial, medical contexts

---

## Troubleshooting

**Persona not activating?**
- Check that the trigger is in `index.yaml`
- Triggers are case-insensitive substrings — make sure they're specific enough
- Check for conflicts with other triggers or commands

**Wrong model loading?**
- Check `config.yaml` → `models` section
- Per-persona model overrides in `index.yaml` take precedence

**Tasks not firing?**
- Ensure heartbeat is configured in OpenClaw
- Check that tasks.md times match your timezone
