# 🎭 Persona Engine

**Give your AI different personalities for different parts of your life.**

The Persona Engine lets you create *personas* — specialized versions of your AI assistant, each with its own voice, knowledge, tools, and boundaries. Say a trigger word, and your AI transforms. Say "chill," and it goes back to normal.

Think of it like outfits for your AI. A nanny outfit for managing the kids. A coach outfit for workouts. A professional outfit for work emails. Same AI, different mode.

---

## How It Works

```
                    ┌─────────────────┐
                    │  You say         │
                    │  something       │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │  Reset trigger?  │──── "chill" / "reset"
                    │  ("chill", etc.) │     ──→ Back to default 🔄
                    └────────┬────────┘
                             │ nope
                             ▼
                    ┌─────────────────┐
                    │ Persona trigger? │──── "nanny mode"
                    │ (from index)    │     ──→ Load Nanny 🍼
                    └────────┬────────┘
                             │ nope
                             ▼
                    ┌─────────────────┐
                    │  Keep current    │
                    │  persona         │
                    └─────────────────┘
```

That's it. Say the magic words → AI switches personality. Say "chill" → back to normal.

---

## 📁 What's Inside

```
persona-engine/
│
├── 📄 README.md          ← You are here!
├── 📄 QUICK-START.md     ← Get running in 5 minutes
├── 📄 LICENSE             ← MIT (do whatever you want)
│
├── ⚙️ config.yaml         ← Global settings (default persona, triggers, models)
├── 📋 index.yaml          ← All personas at a glance
│
├── 🎭 personas/
│   ├── default/           ← Your everyday assistant
│   │   └── soul.md
│   ├── nanny/             ← Full example (kids, meals, pickups — the works)
│   │   ├── soul.md        ← Who the nanny IS
│   │   ├── context.md     ← What it KNOWS (kids, allergies, schedule)
│   │   ├── tools.md       ← What it USES (calendar, reminders)
│   │   └── tasks.md       ← What it DOES on schedule (pickups, bedtime)
│   └── _template/         ← Copy this to make your own!
│       ├── soul.md
│       ├── context.md
│       ├── tools.md
│       └── tasks.md
│
├── 🔨 builder/            ← AI-guided persona creation
│   ├── GUIDE.md           ← Works with ANY AI (paste into ChatGPT, Claude, etc.)
│   ├── SKILL.md           ← OpenClaw skill definition
│   ├── questions.yaml     ← The question bank
│   └── generate.py        ← Auto-generates persona files from answers
│
├── 📚 docs/
│   ├── how-it-works.md    ← Technical deep dive
│   ├── for-openclaw.md    ← OpenClaw-specific setup
│   ├── for-any-ai.md      ← Use with ChatGPT, Claude, Gemini
│   └── isolation.md       ← Context isolation explained
│
└── 💡 examples/
    ├── nanny-walkthrough.md   ← Step-by-step builder narrative
    ├── fitness-coach.md       ← Light persona (voice only)
    └── work-ea.md             ← Moderate persona (voice + tools)
```

---

## 🎭 Personas

| Persona | Triggers | What It Does |
|---------|----------|--------------|
| **Default** | *(always active)* | Friendly everyday assistant |
| **Nanny** | "nanny mode", "hey nanny", "kids mode" | Manages kids' schedules, meals, activities, bedtime |

> 💡 **These are examples.** The real magic is building your own.

---

## 🚀 How to Use

### The short version:

1. **Say a trigger word** → AI switches to that persona
2. **Chat normally** → It responds with that persona's voice and knowledge
3. **Say "chill"** → Back to your default assistant

### Example:

> **You:** Hey nanny, what's Jake's schedule tomorrow?
>
> **Nanny:** Tomorrow's Saturday! Jake has swimming at 10am — I'll remind you to pack his swimsuit and goggles at 9. After that, the day is open. Want me to plan something fun? 🦕

---

## 🔨 Build Your Own

### Option A: Use the Builder (Recommended)

The builder is a conversation. It asks you questions, you answer, and it creates all the files.

**With OpenClaw:**
```
/persona create
```

**With any AI (ChatGPT, Claude, Gemini):**
1. Open a chat
2. Copy-paste everything from [`builder/GUIDE.md`](builder/GUIDE.md)
3. Follow the conversation
4. Get your persona files at the end

### Option B: Copy the Template

```bash
cp -r personas/_template personas/my-persona
```

Edit the files to match your needs. Add an entry to `index.yaml`. Done.

---

## 📖 Learn More

| Doc | What It Covers |
|-----|---------------|
| [QUICK-START.md](QUICK-START.md) | Get running in 5 minutes |
| [How It Works](docs/how-it-works.md) | Technical deep dive — routing, loading, models |
| [For OpenClaw](docs/for-openclaw.md) | Skill install, auto-routing, integration |
| [For Any AI](docs/for-any-ai.md) | Using with ChatGPT, Claude, Gemini |
| [Isolation](docs/isolation.md) | Context isolation levels explained |
| [Nanny Walkthrough](examples/nanny-walkthrough.md) | Full builder conversation example |

---

## 🧩 What Makes a Persona?

A persona is just a folder with markdown files:

| File | Required? | What It Does |
|------|-----------|--------------|
| `soul.md` | ✅ Yes | The persona's identity — voice, tone, personality, boundaries |
| `context.md` | Optional | What it knows — names, schedules, preferences, facts |
| `tools.md` | Optional | What it can use — calendar, reminders, email, etc. |
| `tasks.md` | Optional | What it does on a schedule — daily reminders, weekly check-ins |

A persona can be as simple as a single `soul.md` (just a voice) or as rich as the nanny example (voice + knowledge + tools + daily routine).

---

## 🌟 Examples

### 🍼 Nanny (Full — voice + knowledge + tools + recurring tasks)
> Manages two kids, knows their allergies, tracks soccer practice, reminds you about bedtime. [See the walkthrough →](examples/nanny-walkthrough.md)

### 💪 Fitness Coach (Light — voice only)
> Encouraging workout buddy. No tools, no schedule — just a motivating voice when you need it. [See the example →](examples/fitness-coach.md)

### 💼 Work EA (Moderate — voice + tools)
> Professional executive assistant with calendar and email access. All business, no personal stuff. [See the example →](examples/work-ea.md)

---

## ❓ FAQ

**Do I need to be technical to use this?**
Nope. Personas are just text files. If you can edit a document, you can build a persona.

**Does this work with [my AI]?**
If it reads text, yes. The persona files are plain markdown — paste them into any AI chat.

**Can I have multiple personas active at once?**
Not yet — one at a time for now. Switch between them with trigger words.

**How do recurring tasks actually run?**
That depends on your platform. OpenClaw handles it automatically. For other setups, see [For Any AI](docs/for-any-ai.md).

**Is my data safe?**
Personas use isolation levels to control what data each one can see. See [Isolation](docs/isolation.md).

---

## 📜 License

MIT — do whatever you want with it. See [LICENSE](LICENSE).

---

*Built with ❤️ for people who want their AI to feel more human.*
