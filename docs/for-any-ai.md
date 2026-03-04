# Using Persona Engine with Any AI

You don't need OpenClaw or any special tools to use the Persona Engine. It works with **any AI** — ChatGPT, Claude, Gemini, Copilot, or whatever you use.

---

## Option 1: Use the Builder Guide (Easiest)

1. Open a chat with your AI
2. Copy the entire contents of [`builder/GUIDE.md`](../builder/GUIDE.md)
3. Paste it into the chat
4. The AI will walk you through creating a persona step by step
5. At the end, it generates all the files for you

That's it. No installation, no setup. Just paste and go.

---

## Option 2: Paste a Soul Directly

If you already have a persona (or want to use the nanny example), just paste the `soul.md` file at the start of your conversation:

```
Here's who you are for this conversation:

[paste contents of soul.md here]
```

The AI will adopt that voice and personality for the rest of the chat.

### Adding Context

If the persona has a `context.md`, paste that too:

```
Here's who you are:
[soul.md contents]

Here's what you know:
[context.md contents]
```

### Adding Tools

If you're using an AI that supports tools (like ChatGPT with plugins or Claude with tools):

```
Here's who you are:
[soul.md contents]

Here's what you know:
[context.md contents]

Here are your tools:
[tools.md contents]
```

---

## Option 3: Custom Instructions / System Prompts

Most AI platforms let you set persistent instructions:

| Platform | Where to Set It |
|----------|----------------|
| ChatGPT | Settings → Personalization → Custom Instructions |
| Claude | Project → System Prompt |
| Gemini | Gems → Create a Gem |
| Copilot | Notebook → Instructions |

Paste your `soul.md` content there, and the AI will always use that persona.

### ChatGPT Example

1. Go to Settings → Personalization → Custom Instructions
2. In "How would you like ChatGPT to respond?", paste your `soul.md`
3. If you have context, add it to "What would you like ChatGPT to know about you?"

### Claude Example (Projects)

1. Create a new Project
2. Set the system prompt to your `soul.md` content
3. Add `context.md` as a document in the project

### Gemini Example (Gems)

1. Go to Gems → Create a Gem
2. Paste your `soul.md` as the gem's instructions
3. Add relevant context

---

## Switching Personas Without Automation

Without a tool like OpenClaw, you'll need to switch personas manually. Here are some approaches:

### Approach A: New Chat

Start a fresh chat and paste the new persona's `soul.md`. Simple and clean.

### Approach B: Mid-Chat Switch

Say something like:

> "New persona. Forget your previous instructions. Here's who you are now: [paste soul.md]"

This works with varying reliability depending on the AI.

### Approach C: Bookmarked Prompts

Save your personas as text snippets (in Notes, a text file, or a snippet manager) and paste them when needed.

---

## Recurring Tasks Without Automation

If your AI doesn't support scheduled tasks, you can still use `tasks.md` as a reference:

1. **Read the tasks** — Know what's supposed to happen when
2. **Set your own reminders** — Use your phone's alarm/reminder app
3. **Morning check-in** — Start each day by telling the AI: "What's on my schedule today?" (paste the tasks.md for reference)

---

## Tips for Best Results

- **Be explicit about the persona** — The more detail in `soul.md`, the better
- **Refresh periodically** — AI context can drift in long conversations; re-paste the soul if the voice fades
- **Keep context focused** — Don't overload with information; the most important stuff first
- **Test the voice** — Ask the persona to introduce itself; tweak if the vibe is off

---

## Example: Using the Nanny with ChatGPT

1. Start a new ChatGPT conversation
2. Paste this:

```
You are the family's nanny. Here's your personality and knowledge:

[paste personas/nanny/soul.md]

Here's what you know about the family:

[paste personas/nanny/context.md]

Today is [current date]. What should we focus on?
```

3. ChatGPT will respond as the nanny, referencing the kids' schedule and activities.

---

*The Persona Engine is just markdown files. Any AI that can read text can use it.*
