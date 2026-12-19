---
name: daily-note-review
description: Triage unprocessed daily notes from the My Vault Obsidian vault into existing vault locations. Use when the user asks to review or process daily notes, or do the weekly review.
---

# Daily Note Review

Vault root: `/Users/macbookpro/Documents/My Vault`

## Steps

1. **Find unprocessed notes** — list Markdown files in `Daily/` and filter for `review_status: unprocessed` in their frontmatter.
2. **Read each note** — use `obsidian read path="Daily/YYYY-MM-DD.md"` when the Obsidian CLI is available and the vault is open.
3. **Triage content** — route each item using the Triage Rules below. Leave unclear items in place and flag them for the user.
4. **Mark as processed** — after reviewing the note, set `review_status: processed` and `reviewed_on: YYYY-MM-DD` using `obsidian property:set`. Do not mark a note processed if review or saving could not be completed.
5. **Summarize** — list what was filed, what was left in place, and anything that needs the user's decision.

Process notes in chronological order, oldest first. Skip notes already marked `processed`.

## Finding Unprocessed Notes

Run from the vault root:

```bash
rg -l '^review_status: unprocessed$' Daily
```

Check each match's frontmatter to confirm the property belongs to that note.

## Triage Rules

| Content type | Action |
|---|---|
| Task tied to a named project | Append to a relevant existing note or task list under `Projects/<project>/`. |
| Personal task with no clear project | Append to a relevant existing note under `Areas/<domain>/`. |
| Reference, link, or resource | Append to a relevant existing note under `Areas/<domain>/` or the related project. |
| Content or business idea | Use a relevant existing note under `Projects/` or `Areas/Bussines/`; if no suitable destination exists, leave it in place and flag it. |
| Reflection or journal content | Leave in the daily note; do not move it. |
| Unclear or doesn't fit | Leave in place and flag it in the summary for the user. |

Default to leaving items in place when their destination is uncertain. Do not create notes or folders without the user's explicit instruction. Do not add frontmatter to notes you create unless the destination's existing records require it. Never delete or overwrite notes.

## Routing Map

Use the vault's existing names and spelling:

```text
Archive/  — 🟠
Areas/    — 🟡
  Admin/
  Bussines/
  Culture/       — 🎨
  Exercise/      — 💪
  Family/        — 👨‍👩‍👧
  Food & Drink/
  Health & Body/
  Home/
  Investing/
  Languaje/      — 🗺
  Mindfulness/   — 🧘‍♂️
  Music/         — 🎵
  Network/
  Performance/   — 🏆
  Shop/
  Skill/
  Social/
  Software/
  Sport/
  Swipe/
  Travel/

Projects/ — 🔵
  DIAN.md
  Excalidraw/
  Procuraduria.md
  Procuraduría/
```

The emojis are visual folder markers, not part of the paths. Inspect the current folders and notes before choosing a destination. Do not assume paths such as `Projects/ZazenCodes/` or `Projects/Emanator/`; they are not part of the current vault structure.

## Marking a Note Processed

```bash
obsidian property:set name="review_status" value="processed" path="Daily/YYYY-MM-DD.md"
obsidian property:set name="reviewed_on" value="YYYY-MM-DD" path="Daily/YYYY-MM-DD.md"
```

Use today's local date for `reviewed_on`.

## Output Format

End with a concise summary:

```markdown
## Review Summary — <date range>

**Filed:**
- <item> → <destination>

**Left in place:**
- <YYYY-MM-DD>: <reason>

**Needs your input:**
- <item or note> — <what's unclear>
```
