# Context Isolation — Explained

Isolation controls what data a persona can see. It's like giving each persona its own room — some rooms have open doors, others are locked.

---

## Why It Matters

Imagine you have:
- A **nanny persona** that manages your kids
- A **work persona** that handles professional emails
- A **personal persona** that knows your private thoughts

You probably don't want your nanny persona reading your personal journal. And you *definitely* don't want it accessing adult content. That's what isolation levels are for.

---

## The Four Levels

```
┌─────────────────────────────────────────────────────────┐
│                                                         │
│  🟢 OPEN          Everything is accessible              │
│  ─────────────────────────────────────────────────────  │
│  │  Persona files  ✓                                    │
│  │  Other personas ✓                                    │
│  │  Memory files   ✓                                    │
│  │  Workspace      ✓                                    │
│                                                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  🟡 WORK-SAFE     Professional context only             │
│  ─────────────────────────────────────────────────────  │
│  │  Persona files  ✓                                    │
│  │  Other personas ─ (filtered)                         │
│  │  Memory files   ✗ (personal stuff hidden)            │
│  │  Workspace      ✓ (work-related only)                │
│                                                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  🟠 ADULT-ONLY    Age-gated content access              │
│  ─────────────────────────────────────────────────────  │
│  │  Persona files  ✓                                    │
│  │  Other personas ─ (filtered)                         │
│  │  Memory files   ✓ (with age verification)            │
│  │  Workspace      ✓ (with content ratings)             │
│                                                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  🔴 HARD          Complete isolation — locked room       │
│  ─────────────────────────────────────────────────────  │
│  │  Persona files  ✓ (own folder ONLY)                  │
│  │  Other personas ✗                                    │
│  │  Memory files   ✗                                    │
│  │  Workspace      ✗                                    │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## Level Details

### 🟢 Open

**Who it's for:** General-purpose assistants, personal helpers.

The persona can access everything — your files, memory, other personas' contexts, the full workspace. This is the default.

**Use when:**
- You have one main assistant persona
- There's no sensitive data to protect
- You want maximum flexibility

### 🟡 Work-Safe

**Who it's for:** Professional personas that shouldn't see personal stuff.

Filters out personal memory files, private contexts, and anything not work-related. The persona sees a "clean" version of your workspace.

**Use when:**
- You have a work persona that handles email/calendar
- You share your screen during work
- You want to keep personal and professional separate

**What gets filtered:**
- Personal memory files (MEMORY.md, diary entries)
- Other personas' soul/context files
- Content flagged as personal or sensitive

### 🟠 Adult-Only

**Who it's for:** Personas that deal with age-restricted content.

Similar to open, but with content rating awareness. Only activates for verified adults.

**Use when:**
- The persona handles mature content
- You need age-gating for safety
- Content ratings matter (entertainment, dating advice, etc.)

### 🔴 Hard

**Who it's for:** Personas that must be completely sandboxed.

The persona can ONLY see files in its own folder (`personas/{id}/`). Nothing else. No memory, no workspace, no other personas.

**Use when:**
- **Kids are involved** (nanny, tutor, study buddy)
- **Sensitive data** (medical, financial, legal)
- **Shared devices** (multiple people using the same AI)
- **Safety-critical** (you need absolute certainty about what the persona can see)

**What hard isolation looks like:**

```
The AI's entire world:

personas/nanny/
├── soul.md       ← "I'm the nanny"
├── context.md    ← "Emma is 8, Jake is 5"
├── tools.md      ← "I use the family calendar"
└── tasks.md      ← "Pickup at 2:30"

Everything else: 🚫 Does not exist
```

---

## Setting Isolation

In `index.yaml`, set the `isolation` field:

```yaml
personas:
  - id: nanny
    name: Nanny
    isolation: hard      # ← Completely sandboxed

  - id: work
    name: Work Mode
    isolation: work-safe  # ← No personal data

  - id: default
    name: Default
    isolation: open       # ← Full access
```

---

## Choosing the Right Level

| Persona Type | Recommended | Why |
|-------------|-------------|-----|
| General assistant | `open` | Needs full context to be useful |
| Work/professional | `work-safe` | Keep personal stuff out of work |
| Kids/family | `hard` | Safety first — no adult content leakage |
| Study/education | `hard` | Clean, focused learning environment |
| Fitness/health | `open` or `work-safe` | Needs some personal data (goals, diet) |
| Creative/writing | `open` | Benefits from full context and memory |
| Financial/legal | `hard` | Sensitive data stays contained |

---

## A Note on Trust

Isolation levels are **trust boundaries**, not security guarantees. They tell the AI engine what to load — but the underlying AI model still has its training data and capabilities.

Think of it like giving a babysitter a key to the playroom but not the home office. They *could* probably find the office if they tried, but the lock makes the boundary clear.

For truly sensitive data, combine isolation with:
- Separate AI accounts/sessions
- Different API keys
- Platform-level access controls

---

*When in doubt, use `hard` isolation. You can always relax it later — it's harder to lock down after the fact.*
