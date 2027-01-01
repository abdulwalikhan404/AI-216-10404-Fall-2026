# Lab 01 — GitHub Setup & First Push

## Student Information
- **Name:** Abdul Wali Khan
- **Student ID:** 10404
- **Program:** BS Artificial Intelligence (BSAI), 3rd Semester

## What I Completed
- Verified Python and Git installations in the terminal
- Configured my global Git identity (`user.name` and `user.email`)
- Created my personal AI-216 coursework repository on GitHub (`AI-216-10404-Fall-2026`)
- Set up a clean, scalable semester folder structure
- Added and ran my first Python script (`labs/week01/hello_ai216.py`)
- Created a `.gitignore` file to exclude cache files, virtual environments, and `.env` secrets
- Made multiple meaningful commits and pushed my work to GitHub
- Documented my workflow, reflections, and AI usage log

## Key Git Commands Used
- `git init` — Initialize a local Git repository
- `git status` — Check tracked, untracked, and staged files
- `git add` — Stage changes for the next commit
- `git commit -m "..."` — Save a snapshot of staged changes with a meaningful message
- `git remote add origin <url>` — Connect local repo to GitHub remote
- `git branch -M main` — Rename the default branch to `main`
- `git push -u origin main` — Upload commits to GitHub and set upstream tracking
- `git diff` — Inspect line-by-line unstaged changes before committing
- `git log --oneline` — View a compact history of commits

## What I Learned
- How to initialize a local repository, stage files, and push commits to GitHub cleanly.
- Why `.gitignore` is essential for keeping repositories clean and preventing secrets like API keys in `.env` files from being leaked.
- How writing descriptive commit messages makes project history readable and easier to debug.

## AI Engineering Relevance
Version control is a core engineering practice in AI projects because code, data pipelines, hyperparameters, and documentation evolve constantly:
- **Reproducibility:** Git records the exact code and configuration used for an experiment, allowing you to return to any previous working state.
- **Traceability:** Commit history answers *what* changed, *who* changed it, *when*, and *why*—critical when debugging model regressions.
- **Collaboration:** Branches and pull requests let teams build features, run experiments, and review code safely without overwriting each other's work.

## AI Usage Log

### Tool Used
AI Assistant (Gemini)

### What I Asked
- Help organize my AI-216 Lab 01 repository structure (`AI-216-10404-Fall-2026`), `.gitignore`, root and Week 1 `README.md` templates, and step-by-step Git/GitHub workflow commands.

### What I Used From the Response
- The folder layout, `.gitignore` rules (including `.env`, `__pycache__/`, `.venv/`, and `.vscode/`), Markdown formatting for both README files, and the recommended commit progression.

### What I Verified or Changed Myself
- Verified Python and Git versions on my local machine.
- Ran `labs/week01/hello_ai216.py` in VS Code and confirmed the output matched my student details and installed Python version.
- Reviewed and executed every Git command myself, verified the commits in `git log --oneline`, and confirmed all files appeared on my GitHub repository.
