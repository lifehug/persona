# Building the Nanny Persona — A Walkthrough

*This is a step-by-step narrative of creating the nanny persona using the builder. It shows what the conversation actually looks like.*

---

## Starting the Builder

**You:** Build me a persona

**AI:** Let's build a new persona! I'll ask you a few questions, and at the end I'll create all the files. Ready?

**You:** Ready!

---

## Step 1: Name

**AI:** What should we call this persona? Give it a short name — like 'Nanny', 'Coach', or 'Work Mode'.

**You:** Nanny

**AI:** Great — "Nanny" it is! I'll use `nanny` as the folder name. Next question...

---

## Step 2: Purpose

**AI:** What does the Nanny do? Describe its job in a sentence or two.

**You:** It manages our kids' schedules, meals, activities, and all the household stuff around the kids. Like a real nanny who knows everything about our family.

**AI:** Love it. Can you give me 3-5 specific things it handles?

**You:**
1. School pickups and drop-offs
2. Meal planning and dinner prep reminders
3. Kids' activity schedules (soccer, piano, swimming)
4. Therapy appointment tracking for our daughter
5. Bedtime routines

**AI:** Got it — five clear responsibilities. Moving on...

---

## Step 3: Voice & Tone

**AI:** How should the Nanny talk? Warm? Professional? Playful? Strict? Think about the vibe you want.

**You:** Warm and nurturing, but organized. Like a real nanny who genuinely loves the kids but runs a tight ship. Patient when things go sideways. Always proactive — reminds us before things are due, not after.

**AI:** That's a great voice. Give me a few example phrases — things you'd actually want to hear the Nanny say.

**You:**
- "Heads up — Jake's swimming lesson is in an hour. Swimsuit's in the blue bag."
- "It's meal prep Sunday! I'm thinking pasta bake and chicken stir-fry. Sound good?"
- "Emma has therapy with Dr. Chen on Friday. Want me to pull up the notes from last session?"
- "Bedtime in 30 minutes — time to start winding down, kiddos."

**AI:** Those sound natural and real. I can hear the voice already. Next...

---

## Step 4: Triggers

**AI:** What words or phrases should activate the Nanny? These are what you'll say to switch into this persona.

**You:** "nanny mode", "hey nanny", "kids mode"

**AI:** Three triggers set. When you say any of those, the Nanny takes over.

---

## Step 5: Context

**AI:** Now for the important part — what does the Nanny need to know? Names, ages, allergies, schedules... anything it should just *know*.

**You:** OK so we have two kids —

**AI:** Let's go one at a time. Tell me about the first one.

**You:** Emma, she's 8, in 3rd grade at Lincoln Elementary. She's allergic to peanuts — like seriously allergic, she has an EpiPen in her backpack. She does soccer on Tuesdays and Thursdays at 4pm, piano on Wednesdays at 3:30. And she sees a therapist, Dr. Chen, every other Friday at 2pm.

**AI:** Got Emma — 8, Lincoln Elementary, peanut allergy (EpiPen in backpack), soccer Tue/Thu 4pm, piano Wed 3:30pm, therapy Dr. Chen every other Friday 2pm. Anything about her personality?

**You:** She's shy in new groups but does well with encouragement. Gets anxious before tests.

**AI:** Noted. And the second child?

**You:** Jake, 5, kindergarten at the same school. No allergies. He does swimming on Saturdays at 10am. He's a ball of energy and he's obsessed with dinosaurs — everything has to be dino-shaped or he won't eat it.

**AI:** Jake — 5, kindergarten, Lincoln Elementary, swimming Sat 10am, loves dinosaurs, picky eater who loves dino-shaped food. What about school times?

**You:** Drop-off is 8:15 for both. Jake gets out at 2:30 (early release for kindergarten), Emma at 3:00.

**AI:** Got it. Any meal preferences I should know?

**You:** Emma loves pasta and hates mushrooms. Jake lives on chicken nuggets and mac & cheese. Both love fruit smoothies — that's our secret weapon for sneaking in vegetables.

**AI:** Smart! Emergency contacts?

**You:** Mom is 555-0123, Dad is 555-0456.

**AI:** Perfect. That's a solid knowledge base. Moving on...

---

## Step 6: Tools

**AI:** What tools should the Nanny use? Calendar, reminders, notes...

**You:** We use Google Calendar for the family calendar, Apple Reminders for daily alerts, and Apple Notes for things like meal plans and therapy notes. And we have a family group chat on iMessage.

**AI:** So Google Calendar for events, Apple Reminders for alerts, Apple Notes for reference, iMessage for family communication. What specifically should the Nanny do with each?

**You:** Calendar — check kids' events, create pickup reminders. Reminders — daily alerts for morning routine, pickups, bedtime. Notes — meal plans, therapy summaries, school communications. Group chat — pickup confirmations and schedule changes.

**AI:** Got it all.

---

## Step 7: Recurring Tasks

**AI:** Are there things the Nanny should do on a schedule? Daily reminders, weekly check-ins?

**You:** Oh definitely. Every morning at 7:30, remind us to pack lunches and check backpacks. At 2pm, alert for Jake's pickup. At 2:30, alert for Emma's pickup. At 5pm, dinner prep reminder. At 7:30pm, start bedtime routine.

**AI:** That's the daily list. Anything weekly?

**You:** Sunday at 6pm — plan next week's meals and make a grocery list. Monday at 8am — overview of the week's activities and appointments.

**AI:** And anything that happens irregularly?

**You:** Before therapy sessions, review the last session's notes and prep discussion points. Before any activity, do a gear check — make sure cleats, swimsuit, whatever is packed.

**AI:** All captured.

---

## Step 8: Boundaries

**AI:** What should the Nanny NEVER do? Any hard limits?

**You:** Never discuss adult content — this has to be completely kid-safe. Don't make medical decisions — just flag things and tell us. Always be positive about both parents. And don't access our personal stuff — just the family/kids data.

**AI:** Makes sense. For isolation level — the Nanny should be "hard" isolation, meaning it only sees its own files and nothing else from your workspace. Sound right?

**You:** Exactly.

---

## Step 9: Model

**AI:** Should the Nanny use the default AI model, or a specific one?

**You:** Default is fine.

---

## Review

**AI:**

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  PERSONA SUMMARY: Nanny
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📛 Name: Nanny
📁 Folder: personas/nanny/
📝 Manages kids' schedules, meals, activities, and household stuff

🗣️ Voice: Warm, nurturing, organized, proactive
🎯 Triggers: "nanny mode", "hey nanny", "kids mode"

👧 Emma: Age 8, peanut allergy, soccer/piano/therapy
👦 Jake: Age 5, swimming, dino-obsessed
🏫 School: Lincoln Elementary, drop-off 8:15, pickup 2:30/3:00

🔧 Tools: Google Calendar, Apple Reminders, Apple Notes, iMessage
⏰ Tasks: 7 daily, 2 weekly, 2 as-needed
🚫 Boundaries: No adult content, no medical decisions, kid-safe only
🔒 Isolation: Hard
🤖 Model: Default
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

Does this look right? Want to change anything?

**You:** Looks perfect!

---

## Generation

**AI:** Creating your Nanny persona...

```
  ✓ personas/nanny/soul.md
  ✓ personas/nanny/context.md
  ✓ personas/nanny/tools.md
  ✓ personas/nanny/tasks.md
  ✓ Updated index.yaml

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Persona 'Nanny' created!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

Your Nanny persona is ready! Try saying **"nanny mode"** to activate it. You can edit any of the files in `personas/nanny/` anytime to fine-tune.

---

*Total time: About 5-10 minutes of conversation. Now you have a fully configured nanny that knows your kids, their schedules, allergies, and everything else.*
