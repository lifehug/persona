# 🚀 Quick Start

Get the Persona Engine running in 5 steps.

---

## Step 1: Get the Files

```bash
git clone https://github.com/your-org/persona-engine.git
cd persona-engine
```

Or just download/copy the folder — no installation required.

---

## Step 2: Look Around

Open the folder and explore:

- **`config.yaml`** — Global settings (which persona loads by default, trigger words)
- **`index.yaml`** — List of all personas
- **`personas/`** — The actual persona folders

Check out the nanny example in `personas/nanny/` — it's fully built with a voice, knowledge about the kids, tools, and a daily schedule.

---

## Step 3: Try a Trigger

If you're using OpenClaw or a bot that reads the config:

> **Say:** "nanny mode"
>
> **AI switches to the nanny voice** and starts responding with knowledge about the kids, their schedule, and activities.
>
> **Say:** "chill"
>
> **AI switches back** to the default assistant.

If you're using ChatGPT, Claude, or another AI — paste the contents of `personas/nanny/soul.md` into your chat and see the voice change.

---

## Step 4: Build Your Own

**Quick way — copy the template:**

```bash
cp -r personas/_template personas/my-persona
```

Edit the files inside, then add your persona to `index.yaml`.

**Guided way — use the builder:**

Copy the contents of `builder/GUIDE.md` into any AI chat. It'll walk you through creating a persona step by step — asking about voice, triggers, context, tools, and boundaries. At the end, it generates all the files for you.

---

## Step 5: Make It Yours

Customize anything:

- **Change the default persona** → Edit `config.yaml`
- **Add reset triggers** → Words that snap you back to default
- **Switch AI models** → Set per-persona models in `index.yaml`
- **Add context** → Put names, schedules, and preferences in `context.md`
- **Set up recurring tasks** → Daily and weekly routines in `tasks.md`

---

## That's It! 🎉

You now have an AI that can switch between different personalities on command. Explore the [docs](docs/) for deeper dives, or check out the [examples](examples/) for inspiration.

**Next steps:**
- 📖 [How It Works](docs/how-it-works.md) — Under-the-hood technical details
- 🍼 [Nanny Walkthrough](examples/nanny-walkthrough.md) — See the full builder conversation
- 💪 [Fitness Coach Example](examples/fitness-coach.md) — A minimal persona in 2 minutes
- 🔒 [Isolation Levels](docs/isolation.md) — Control what each persona can see
