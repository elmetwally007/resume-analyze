<p align="center"><img src="assets/icon.png" width="96" alt="Resume Analyzer icon"></p>

<h1 align="center">Resume Analyzer</h1>

<p align="center">
A free, open-source desktop app that checks how well your resume fits a job, reviews its design,
and builds a cleaner resume tailored to that job.<br>
<b>Runs 100% offline. No account, no API keys, and your resume never leaves your computer.</b>
</p>

![Fit and design report](docs/screenshots/fit-report.png)

<p align="center"><i>Light and dark themes. It follows your Windows setting, or pick one from the ☀ / 🌙 button.</i></p>

## Features

**1. Job fit check.** Drop in your resume (PDF, DOCX or TXT) and paste a job post. You get:
- a match score plus separate scores for skills, experience, education and keywords
- the skills the job wants that you have, and the ones you're missing (must-have vs nice-to-have),
  with a suggestion for each
- your years of experience calculated from your dates, compared with what the job asks for
- strengths, likely recruiter concerns (gaps, short stints, missing dates), and job keywords
  you could mirror

**2. Design review.** It checks things recruiters and applicant tracking systems (ATS) care about:
length, multi-column layouts, tables, images, fonts and sizes, contact details, standard section
headings, bullet use, consistent dates and section order. Then it recommends a template.

**3. Auto-create resume.** It builds a new version of *your* resume, tailored to the job:
- rewrites weak openings ("Responsible for…", "Worked on…") with action verbs
- puts the bullets most relevant to the job first
- groups your skills and lists the ones the job asks for first
- writes a targeted summary and orders sections for your experience level
- uses one date format everywhere
- never adds skills or claims you don't have. It lists what you could add instead.

**4. Build your own resume, your way.** Start from your improved resume, an example outline, or
a completely empty page, then:
- fill in guided forms for every section (personal details, summary, skills, experience, projects,
  education, certifications, languages) with tips and examples. Add, duplicate, delete and reorder
  jobs, degrees, projects and skill groups. "I currently work here" fills in the end date for you
- check your bullets: weak openings are flagged, and **Strengthen wording** fixes them in one click
- drag sections into any order, untick to hide one, rename any heading, and add your own sections
  (Volunteering, Awards, Publications, Courses, Interests, References, or anything you like)
- design it in the **Design** tab: 8 templates (**Modern, Classic, Minimal, Executive, Creative,
  Compact, Elegant, Bold**), 12 accent colors or any custom color, 10 fonts, text size, header
  style and color, one-column or sidebar layout, spacing, heading style, lines under headings,
  and A4 or Letter paper
- power users can edit everything as plain text in the **Text** tab
- everything updates in the live preview as you type. Your work is saved automatically, and you can
  save and open drafts (`.json`) to keep several versions
- export to **PDF, Word (DOCX) or plain text** with the design you picked

![Resume builder: guided forms and live preview](docs/screenshots/builder.png)

![Design tab: templates, colors, fonts and layout (dark theme)](docs/screenshots/builder-design.png)

**Optional local AI.** If you have [Ollama](https://ollama.com) running on your computer, the app
can polish the wording with a local model (for example `llama3.2`). It's off by default, and it
also runs entirely on your machine. A safety check throws away any rewrite that adds new numbers.

## Install (Windows)

**Easiest:** download `ResumeAnalyzer-Setup-x.y.z.exe` from the
[Releases](../../releases) page, run it, and tick *Create a desktop icon*.

**From source:** clone or download this repository, then double-click `install.bat`. It finds
Python 3.10 to 3.13 (or installs it with winget), builds the app, and adds Desktop and Start Menu
shortcuts. Run `uninstall.bat` to remove it.

**macOS / Linux (from source):**

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

## How it works

Everything is plain Python running on your machine:

| Part | File |
| --- | --- |
| Read PDF / DOCX / TXT, plus layout facts (pages, fonts, columns, tables, images) | `resume_analyzer/parser.py` |
| Skills taxonomy (about 470 skills with aliases, across many fields) | `resume_analyzer/data/skills.txt` |
| Split a resume into sections, roles, dates and bullets | `resume_analyzer/structure.py` |
| Job parsing, matching and scoring | `resume_analyzer/analyzer.py` |
| Design and ATS rules | `resume_analyzer/design.py` |
| Tailored resume generator | `resume_analyzer/tailor.py` |
| Resume builder (forms, sections, design panel, drafts) | `resume_analyzer/builder.py` |
| Editable text format | `resume_analyzer/markup.py` |
| Templates, colors, fonts, PDF and DOCX export | `resume_analyzer/render.py` |
| Optional Ollama integration | `resume_analyzer/local_llm.py` |
| Desktop window (PySide6 / Qt) | `resume_analyzer/app.py` |

The score is a weighted mix: skills 45%, experience 25%, keywords 20%, education 10%.
Must-have skills count twice as much as nice-to-have ones. A skill you have also counts for the
skills it implies (for example, Power BI counts for "Business Intelligence").

**Limits:** matching uses a skills list and simple rules, not a language model. It can miss
skills that aren't in the list or that are phrased unusually. Scanned (image-only) PDFs can't be
read. To fix a missed skill, add it to `skills.txt`.

## Build the Windows installer yourself

```powershell
pip install -r requirements-dev.txt
pyinstaller --noconfirm ResumeAnalyzer.spec          # -> dist\Resume Analyzer\
iscc /DAppVersion=2.0.0 packaging\installer.iss      # -> Output\ResumeAnalyzer-Setup-2.0.0.exe (needs Inno Setup)
```

Or push a tag like `v2.0.0`. The **Release** GitHub Action builds the installer and a portable
zip, then attaches them to a GitHub release.

## Contributing

Pull requests are welcome, especially new skills for your field. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
