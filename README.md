# Phaze AI · 4-Agent Content System Kit

> Built from the **Build Your AI Agent Content System** guide by Manthan Jethwani (Phaze AI).
> Adapted for **Google Antigravity IDE** (instead of VS Code) and pre-loaded with all 4 agent skills, prompts, and templates so you can be live in ~10 minutes.

---

## How to Run

1. Install Ollama from [ollama.com](https://ollama.com)
2. Run `ollama run llama3` in your terminal (just one time to download the model)
3. Double-click `run.bat` (Windows) or execute `./run.sh` (Mac/Linux)
4. The app opens in your browser automatically at `http://localhost:8501`
5. Enter your topic → click "Generate Content" → get your output!

---

## What's inside

```
phaze-ai-kit/
├── README.md                          ← you are here
├── skills/
│   ├── content-scraper/SKILL.md       ← Agent 01
│   ├── content-validator/SKILL.md     ← Agent 02
│   ├── my-voice-writer/SKILL.md       ← Agent 03
│   └── hook-generator/SKILL.md        ← Agent 04
├── prompts/
│   ├── 01_create_content_scraper.txt
│   ├── 02_create_content_validator.txt
│   ├── 03_train_voice.txt
│   ├── 04_create_voice_writer.txt
│   ├── 05_create_hook_generator.txt
│   ├── pipeline_scrape_validate.txt   ← daily research command
│   └── pipeline_full_4agent.txt       ← full end-to-end run
├── voice-training/
│   └── my-past-scripts.md             ← paste 20-30 of your reels here
└── output/                            ← agents will write results here
```

---

## Phase 1 · Open Antigravity (replaces "Install VS Code")

You already have **Google Antigravity** installed. It is a VS Code fork, so every command from the original Phaze AI guide works the same way.

1. Launch **Antigravity**.
2. Open this `phaze-ai-kit` folder: **File → Open Folder → select `phaze-ai-kit`**.
3. Open the built-in terminal: **View → Terminal**, or press **`Ctrl+` ` (backtick)** on Windows / Linux, **`Cmd+` `** on Mac.
4. (Recommended) Settings → Agent → set **Terminal Command Auto Execution** to **Request Review** so you stay in control of what runs.

Everything from Phase 2 onwards runs inside this terminal. Keep it open.

---

## Phase 2 · Install & activate Claude Code (inside Antigravity)

Claude Code is a terminal-based AI agent that can read files, write scripts, install tools, and chain actions.

**Requirement:** Active Claude Pro or Team subscription (~$20/month) at [claude.ai](https://claude.ai).

1. Click the **Extensions** icon in Antigravity's left sidebar (or press `Ctrl+Shift+X`).
2. Search for **Claude Code** and click **Install** (publisher: Anthropic). Trust the publisher when prompted.
3. In the terminal, type:
   ```bash
   claude
   ```
   and press **Enter**.
4. Sign in with your Anthropic account when prompted.
5. Verify it works:
   ```
   Tell me what files are in this folder
   ```
   If Claude lists files (README.md, skills/, prompts/, etc.) — you are live.

---

## Phase 3 · Install Apify scraping skills

Adds Instagram / YouTube / Twitter scraping capabilities to Claude Code.

In the Antigravity terminal, run:

```bash
npx skills add https://github.com/apify/agent-skills
```

Wait ~30 seconds. Then verify in Claude Code:

```
What scraping skills do you have available?
```

You should see Instagram, YouTube and Twitter scrapers listed.

> **Apify token:** Apify scrapers require a free Apify account. When prompted, sign up at [apify.com](https://apify.com), grab your API token from **Settings → Integrations**, and paste it when Claude asks.

---

## Phase 4 · Install Content Strategy + AI Labs writing skills

```bash
npx skills add https://github.com/coreyhaines31/marketingskills --skill content-strategy
npx skills add https://github.com/ailabs-393/ai-labs-claude-skills
```

Verify:
```
What content strategy and writing skills do you have available?
```

---

## Phase 5–8 · The 4 agent skills (already pre-written for you)

The original guide tells you to *prompt Claude to create* each skill. I've already written them for you in `skills/`. You have **two ways** to install them:

### Option A — One-shot install (fastest)

Paste this into Claude Code:

```
Read every SKILL.md file under the ./skills/ directory of my current
workspace. For each one, register it as a Claude Code skill using its
filename's parent directory as the skill name. Then list all newly
registered skills back to me.
```

### Option B — Use the original Phaze AI prompts (one at a time)

The exact prompts from the PDF are in `prompts/`:

| File | What it does |
|---|---|
| `01_create_content_scraper.txt` | Creates Agent 01 |
| `02_create_content_validator.txt` | Creates Agent 02 |
| `03_train_voice.txt` | Trains Claude on your past scripts |
| `04_create_voice_writer.txt` | Creates Agent 03 |
| `05_create_hook_generator.txt` | Creates Agent 04 |

Open each file, copy its contents, paste into Claude Code, hit Enter.

> **Before you run prompt 01:** edit it and replace `[paste 3-5 competitor handles here]` with the Instagram/YouTube/Twitter handles you want to track.

> **Before you run prompt 03:** open `voice-training/my-past-scripts.md` and paste 20–30 of your past reel scripts into the placeholders.

---

## Daily use · Run the pipeline

Once everything is installed, your daily workflow is just one prompt.

**Morning research (Agent 01 + 02):**
```
Run content-scraper, then immediately pass the results to
content-validator. Give me the final ranked topic list and one
recommended script topic for today's reel.
```
→ also saved as `prompts/pipeline_scrape_validate.txt`.

**Full pipeline (all 4 agents):**
```
Run content-scraper, then content-validator, then my-voice-writer,
then hook-generator.

Topic for today: [paste today's topic here]

Give me:
1. Validated topic confirmation with average views
2. Full script in my voice — no hook included
3. Five hooks with confidence scores
4. Recommended hook to use today with reason why
```
→ also saved as `prompts/pipeline_full_4agent.txt`.

Total time end-to-end: under 3 minutes.

---

## Troubleshooting

| Symptom | Fix |
|---|---|
| `claude: command not found` | The Claude Code extension didn't add it to PATH. Reopen the terminal, or reinstall the extension. |
| `npx skills add` fails | Install Node.js 18+ from [nodejs.org](https://nodejs.org), then retry. |
| Apify scraper returns 0 results | Your Apify free tier may be exhausted, or the keyword/handle is too narrow. Add an Apify token in `.env` or upgrade. |
| Whisper transcription fails | Install ffmpeg (`brew install ffmpeg` on Mac, `winget install ffmpeg` on Windows). |
| Claude says "I don't see that skill" | Run `claude /skills` to list registered skills. Re-run Option A from Phase 5. |

---

Built for Harshil · April 2026
Original guide © Manthan Jethwani / Phaze AI · [phazeai.com](https://phazeai.com)
