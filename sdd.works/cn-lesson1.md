[vc_row][vc_column][vc_column_text css="" el_id="page-top"]

Back to Home
[/vc_column_text][vc_column_text css="" el_id="tools-prep-top"]

[2026-07-29] RSG Singapore Agent Programming & SDD Workshop

Tool Guide and First SDD Experience

[/vc_column_text][vc_tta_tabs title_tag="h4" active_section="1" el_id="tools-prep" el_class="sdd-lesson-tabs"][vc_tta_section i_icon_fontawesome="fa fa-regular fa-comments" add_icon="true" title="Communicate Effectively with AI" tab_id="1778205591113-0e89b903-497d"][vc_column_text css=""]

#1 Language for talking to AI — Markdown basics
Markdown is a lightweight markup language that formats text with simple symbols so writers can focus on content instead of layout. Below are the syntax patterns most often used when writing prompts:

SYNTAX	MARKDOWN	EFFECT
Heading	# Heading / ## Subheading	1–6 # marks for heading levels 1–6
Bold	**bold**	bold
Italic	*italic*	italic
List	- item or 1. item	Bullet list / numbered list
Link	[link text](URL)	Clickable link
Code	`code` or ```code block```	Inline code / code block
Quote	> quoted text	Blockquote
Divider	---	Horizontal rule
Table	| Column | Column |
|------|------|
| Cell | Cell |	Pipe-separated columns; second row separates header from body
#2 Collaboration tools and Markdown editors
RSG Singapore Jul 27 Workshop shared doc: https://hedgedoc.pro/tpB6lf4fScGI29H_eXHlXg?edit
HedgeDoc.pro: a simple multiplayer online collaboration tool
Free offline Markdown editor for personal use: Sublime Text
Markdown cheat sheet (online) / Markdown cheat sheet (download)
#3 Markdown example
Guess: what language could this page you are reading be written in?

Create a new file in HedgeDoc.pro. In the top-left, find the three view options shown below: View (eye) / Both (two columns) / Edit (pencil)

Choose the middle "Both" view (two-pane icon), then paste the following Markdown into the dark editor on the left.
[terminal]

# Talking with AI

## #1 Language for talking to AI — Markdown basics

Markdown is a lightweight markup language that formats text with simple symbols so writers can focus on content instead of layout. Below are the syntax patterns most often used when writing prompts:

| Syntax | Markdown | Effect |
|------|--------------|---------|
| Heading | `# Heading` / `## Subheading` | 1–6 # marks for heading levels 1–6 |
| Bold | `**bold**` | **bold** |
| Italic | `*italic*` | *italic* |
| List | `- item` or `1. item` | Bullet list / numbered list |
| Link | `[link text](URL)` | Clickable link |
| Code | `` `code` `` or ` ```code block``` ` | Inline code / code block |
| Quote | `> quoted text` | Blockquote |
| Divider | `---` | Horizontal rule |
| Table | `| Column | Column |`<br>`|------|------|`<br>`| Cell | Cell |` | Pipe-separated columns; second row separates header from body |

[/terminal]

You should see a result like the screenshot below:


[/vc_column_text][/vc_tta_section][vc_tta_section i_icon_fontawesome="fa fa-solid fa-laptop-code" add_icon="true" title="Dev tools" tab_id="1778124287082-39ea2d6b-3882"][vc_column_text css=""]

Dev setup (1): Node.js
FILE NAME	VERSION	NOTE	DOWNLOAD LINK
Node.js	v26.20	Open-source, cross-platform JavaScript runtime — required	Mac — Apple silicon (ARM) and Intel (x64)
Windows - x64
Windows - ARM64
After downloading, install Node.js. You will need it to install packages and build apps later.
Verify Node.js is installed: open a terminal

OPERATING SYSTEM	OPERATION
Windows built-in command line	Method 1: press Windows key + R, type cmd, press Enter
Method 2: open Start, search for "Command Prompt", open it
macOS built-in Terminal	Method 1: Spotlight search Terminal, press Enter
Method 2: open Applications, find Terminal, open it
In the terminal, run the command below to verify Node.js (Mac Terminal example; Windows users use the same command in Command Prompt):

[terminal]node --version[/terminal]

If you see a version like v22.0.0, the install succeeded.



Dev setup (2): Git
WINDOWS ONLY

Mac users: skip this block — Git is often already available via Xcode Command Line Tools or can be installed later if needed.

Step 1: On Windows, install Git manually. During setup you may be asked to restart your computer before Git is ready to use.
Step 2: Open Command Prompt or Windows Terminal, then run:
[terminal]winget install --id Git.Git[/terminal]


Dev setup (3): IDE
Pick any of the following agentic coding tools. No preference order.

#	TOOL	NOTES	LINK
1	Claude Code	Anthropic’s agentic coding CLI / IDE workflow	Docs
2	Codex	OpenAI’s agentic coding agent	Website
3	Cursor	AI-native code editor	Download
Dev setup (4): Install the home-made rules and skills from Wooden Sword Dojo
Copy the command below, paste it into the terminal, then press Enter.

[terminal]npx sdd-full-global@latest init[/terminal]


When prompted “OK to proceed? (y)”, type y and press Enter.
Choose an IDE

In the installer, use the ↑ ↓ keys to highlight your IDE (Claude Code, Codex, or Cursor), then press Space to select it


Critical: press Space once so a green/selection marker appears before your chosen IDE. If you only highlight an option without pressing Space, the installer may install the first listed IDE instead.


Wait a moment until installation finishes



Reopen the IDE and confirm the skills are installed.
Your tooling is ready — you can start agentic programming.
[/vc_column_text][/vc_tta_section][vc_tta_section i_icon_fontawesome="fa fa-solid fa-code" add_icon="true" title="Project init" tab_id="1783170715372-f8ee5c6b-8348"][vc_column_text css=""]

Initialize the project and unlock these capabilities:
CAPABILITY	DESCRIPTION
ChatGpt	Conversational AI for natural-language planning, summaries, and assistant replies in the myday app.
Google Maps	Geocoding, place search, and map data for addresses, nearby points of interest, and routes.
Open-Meteo	General weather forecasts (temperature, conditions, humidity, wind); no API key required.
Pandorium	Zodiac and natal-chart insights—planetary positions and transits via MCP.
Tripadvisor	Nearby restaurants and venues—place details, hours, and review enrichment (Tripadvisor Terra API).
Step 1: Create an empty project folder
Mac: ~/sdd/myday
Windows: c:/sdd/myday
Step 2: Open this folder in your IDE

Open Claude Code, Codex, or Cursor
Open the project folder (File → Open Folder / equivalent)
Select the ./myday folder you just created


Step 3: Enter the following instruction in your IDE agent chat:
[terminal]

Pull the latest files from this repository: https://github.com/ethanhuangcst/myday.git

[/terminal]

Step 4: Verify if all API keys are entered.
Step 5: Copy the contents of 3.prompt.md into your IDE agent chat and submit

[Note] Record your start time and finish time
[/vc_column_text][/vc_tta_section][/vc_tta_tabs][vc_column_text css=""]

↑ Back to top
[/vc_column_text][vc_column_text css=""]

Back to Home
[/vc_column_text][/vc_column][/vc_row]