# How It Works — Technical Deep Dive

This document explains the routing logic, file loading, and model switching under the hood. It's written for developers who want to integrate the Persona Engine into their own systems.

---

## The Routing Flow

When a message arrives, the engine follows this path:

```
 ┌──────────────────────────────┐
 │      Message Arrives         │
 └──────────────┬───────────────┘
                │
                ▼
 ┌──────────────────────────────┐
 │  Check Reset Triggers        │
 │  ("chill", "reset", etc.)    │
 │                              │
 │  Match? → Load default       │
 │           persona + respond  │
 └──────────────┬───────────────┘
                │ No match
                ▼
 ┌──────────────────────────────┐
 │  Check Upgrade Triggers      │
 │  ("lock in", "planning mode")│
 │                              │
 │  Match? → Switch to          │
 │           planning model     │
 └──────────────┬───────────────┘
                │ No match
                ▼
 ┌──────────────────────────────┐
 │  Check Persona Triggers      │
 │  (from index.yaml)           │
 │                              │
 │  Match? → Load that persona  │
 └──────────────┬───────────────┘
                │ No match
                ▼
 ┌──────────────────────────────┐
 │  Use Current Persona         │
 │  (or default if none active) │
 └──────────────────────────────┘
```

### Trigger Matching

Triggers are matched as **case-insensitive substrings** of the incoming message. The first match wins.

```python
message = user_input.lower()
for trigger in reset_triggers:
    if trigger.lower() in message:
        return load_default_persona()

for trigger in upgrade_triggers:
    if trigger.lower() in message:
        return switch_to_planning_model()

for persona in index['personas']:
    for trigger in persona['triggers']:
        if trigger.lower() in message:
            return load_persona(persona['id'])

return use_current_persona()
```

### Priority

1. **Reset triggers** always win (you can always escape to default)
2. **Upgrade triggers** change the model but keep the current persona
3. **Persona triggers** switch the active persona
4. **No match** continues with whatever persona is currently active

---

## File Loading

When a persona is activated, the engine loads its files into the AI's context:

```
personas/{id}/
├── soul.md      ← Always loaded (system prompt)
├── context.md   ← Loaded if exists (knowledge base)
├── tools.md     ← Loaded if exists (tool instructions)
└── tasks.md     ← Loaded if exists (scheduled actions)
```

### Loading Order

1. **soul.md** → Injected into the system prompt. This defines *who* the AI is.
2. **context.md** → Appended to system context. This is *what* the AI knows.
3. **tools.md** → Defines available tools and how to use them.
4. **tasks.md** → Parsed for scheduled/recurring tasks (implementation varies by platform).

### Minimal Load

Only `soul.md` is required. A persona can be as simple as:

```
personas/motivator/
└── soul.md    ← Just a voice, nothing else
```

---

## Model Switching

The engine supports two model tiers defined in `config.yaml`:

```yaml
models:
  default: anthropic/claude-sonnet-4-6    # Fast, everyday use
  planning: anthropic/claude-opus-4-6     # Deep thinking
```

- **Default model** is used for all regular interactions
- **Planning model** activates on upgrade triggers ("lock in")
- Per-persona model overrides are set in `index.yaml`

```yaml
personas:
  - id: researcher
    model: anthropic/claude-opus-4-6    # Always use the heavy model
```

---

## Context Isolation

Each persona can define an isolation level that controls what data it can access:

| Level | Description | Use Case |
|-------|-------------|----------|
| `open` | Full access to all context | General assistants |
| `work-safe` | Filters personal/sensitive content | Professional personas |
| `adult-only` | Restricted to verified adults | Age-gated content |
| `hard` | Complete isolation — only own context | Kid-safe, sensitive data |

See [isolation.md](isolation.md) for full details.

---

## State Management

The engine tracks:

- **Current persona** — Which persona is active
- **Current model** — Which AI model is in use
- **Persona history** — Stack of previously active personas (for "back" navigation)

State can be stored in memory (session-based) or persisted to a file:

```json
{
  "current_persona": "nanny",
  "current_model": "default",
  "history": ["default"],
  "activated_at": "2026-03-04T10:30:00Z"
}
```

---

## Recurring Tasks

Tasks defined in `tasks.md` are platform-dependent. The Persona Engine defines the *what* and *when* — the platform decides *how* to execute them.

| Platform | Implementation |
|----------|---------------|
| OpenClaw | Heartbeat checks + scheduled sessions |
| Custom bot | Cron jobs or task scheduler |
| Manual | User sets their own reminders |

The `tasks.md` format is intentionally human-readable so it works even without automation — you can just read it and set reminders yourself.

---

## Extending the Engine

### Custom Trigger Logic

Override the default substring matching with your own:

```python
def match_trigger(message, triggers):
    # Example: regex matching
    for pattern in triggers:
        if re.search(pattern, message, re.IGNORECASE):
            return True
    return False
```

### Additional File Types

Add custom files to a persona folder — the engine ignores files it doesn't recognize:

```
personas/researcher/
├── soul.md
├── context.md
├── tools.md
├── tasks.md
├── prompts/          ← Custom prompt templates
├── knowledge/        ← Reference documents
└── scripts/          ← Automation scripts
```

### Multi-Persona Routing (Future)

The current design activates one persona at a time. Future versions may support:
- Context-based auto-routing (detect topic → switch persona)
- Multi-persona conversations (two personas collaborating)
- Persona inheritance (child personas extending parents)
