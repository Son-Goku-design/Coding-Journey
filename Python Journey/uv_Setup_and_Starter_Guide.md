# `uv` Setup & Starter Guide for Learning Python

Welcome! This guide walks you through installing **`uv`** (made by [Astral](https://astral.sh/)) and using it to manage Python versions, run your learning scripts, and build full Python projects.

---

## Why Use `uv` for Your Python Journey?

Normally, Python beginners run into confusing setup hurdles involving multiple separate tools:
- Downloading Python installers manually (or using `pyenv`)
- Creating virtual environments with `python -m venv .venv`
- Activating environments (`source .venv/bin/activate`)
- Installing packages with `pip install ...`

**`uv` replaces all of those with one ultra-fast tool.** It installs Python for you, isolates your project's libraries automatically, and runs your code with a single command.

> **Official Documentation:** [docs.astral.sh/uv](https://docs.astral.sh/uv/)

---

## Step 1: Install `uv`

### macOS & Linux (Recommended Standalone Installer)
Open your terminal and run:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

*(Alternatively, on macOS you can install via Homebrew: `brew install uv`)*

### Windows (PowerShell)
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

*(Alternatively, via WinGet: `winget install --id=astral-sh.uv -e`)*

### Verify & Update
Restart your terminal (so `uv` is on your `PATH`), then verify the installation:

```bash
uv --version
```

If you used the standalone installer, you can update `uv` anytime with:

```bash
uv self update
```

> 📖 **Docs:** [Installing uv](https://docs.astral.sh/uv/getting-started/installation/)

---

## Step 2: Install & Manage Python Versions

You do not need a pre-installed Python on your computer—`uv` can download and manage Python versions for you.

1. **Install the latest Python version:**
   ```bash
   uv python install
   ```

2. **Install a specific version (e.g., Python 3.12):**
   ```bash
   uv python install 3.12
   ```

3. **See installed and available Python versions:**
   ```bash
   uv python list
   ```

4. **Upgrade managed Python patch versions:**
   ```bash
   uv python upgrade
   ```

> 📖 **Docs:** [Installing Python](https://docs.astral.sh/uv/guides/install-python/)

---

## Tutorial 1: Running Single-File Learning Scripts

When you are practicing lessons from early modules (like Modules 1–5 in [`Python_Journey.md`](./Python_Journey.md)), you often just have a single `.py` file rather than a full project folder. `uv run` handles this cleanly.

### 1. Run a Basic Python Script
Create a file named `hello.py`:

```python
name = input("What is your name? ")
print(f"Hello, {name}! Welcome to Python with uv.")
```

Run it with:

```bash
uv run hello.py
```

### 2. Open an Interactive Python Shell (REPL)
Want to quickly test an expression or data type?

```bash
uv run python
```

Type `exit()` or press `Ctrl+D` to leave the REPL.

### 3. Run a Single Script That Needs Third-Party Packages
Suppose you want to try a library like `rich` (for colorful terminal output) or `requests` (for web APIs) in a standalone script without setting up a full project:

- **Option A — Temporary / one-off dependency with `--with`:**
  ```bash
  uv run --with rich hello.py
  ```

- **Option B — Save dependencies right inside the `.py` file (Inline Script Metadata / PEP 723):**
  ```bash
  uv add --script hello.py rich
  ```
  `uv` automatically adds a comment block at the top of `hello.py`:
  ```python
  # /// script
  # dependencies = [
  #     "rich",
  # ]
  # ///
  ```
  Now, every time you run `uv run hello.py`, `uv` automatically creates an isolated cached environment with `rich` and runs your script!

> 📖 **Docs:** [Running scripts](https://docs.astral.sh/uv/guides/scripts/)

---

## Tutorial 2: Creating a Real Python Project

For larger exercises, multi-file code, or **Milestone Projects**, create a structured project with `uv init`.

### 1. Create a New Project
```bash
uv init my-first-project
cd my-first-project
```

*(Tip: To initialize inside an existing empty folder, run `uv init`. To specify a Python version, add `--python 3.12`.)*

### 2. Understand the Generated Files
Inside `my-first-project`, `uv` sets up:
- **`pyproject.toml`** — The project configuration file (name, Python requirement, dependencies).
- **`.python-version`** — Records the exact Python version pinned for this project.
- **`main.py`** — Starter Python file you can edit or replace.
- **`README.md`** — Project documentation template.

Once you run or add packages, `uv` also creates:
- **`.venv/`** — Your project's private virtual environment (libraries installed here stay isolated from other projects).
- **`uv.lock`** — A lockfile recording exact package versions so your project runs the exact same way on any machine.

### 3. Run Your Project Code
```bash
uv run main.py
```
`uv` automatically creates `.venv/` if it doesn't exist yet and runs `main.py` inside it—no manual activation needed.

### 4. Add and Remove Packages
Suppose you want to fetch data from an API using `requests`:

```bash
uv add requests
```

To add developer-only tools (like `pytest` for testing or `ruff` for linting/formatting):

```bash
uv add --dev pytest ruff
```

To remove a package you no longer need:

```bash
uv remove requests
```

### 5. Run Tools Inside Your Project
```bash
uv run pytest
uv run ruff check
```

### 6. Sync an Existing Project (e.g., from GitHub)
If you clone or copy a `uv` project onto another computer, install all locked dependencies into `.venv/` with:

```bash
uv sync
```

> 📖 **Docs:** [Working on projects](https://docs.astral.sh/uv/guides/projects/)

---

## Tutorial 3: Using Command-Line Tools (`uvx` / `uv tool`)

Python has many helpful developer tools (like `ruff` for checking code style). `uv` lets you run them without polluting your project dependencies:

- **Run a tool once without installing it permanently (`uvx` is an alias for `uv tool run`):**
  ```bash
  uvx pycowsay "Keep learning Python!"
  uvx ruff check .
  ```

- **Install a tool globally so it's always available in your terminal:**
  ```bash
  uv tool install ruff
  ```

> 📖 **Docs:** [Using tools](https://docs.astral.sh/uv/guides/tools/) & [Tools concept guide](https://docs.astral.sh/uv/concepts/tools/)

---

## Tutorial 4: AI/ML & Data Science Stack with `uv` (Stage 3–4 Preview)

Once you reach **Stage 3 (Modules 09–11)** and **Stage 4 (Modules 12–14)** of [`Python_Journey.md`](./Python_Journey.md), `uv` handles heavy scientific and AI dependencies cleanly with lockfiles:

```bash
# Create a dedicated AI/Data project (Python 3.12 or 3.13)
uv init ml-project --python 3.12
cd ml-project

# Core Data Science, SQL & Classical ML stack
uv add numpy pandas polars duckdb scikit-learn xgboost shap matplotlib seaborn pydantic

# Code quality, static typing & automated tests
uv add --dev pytest ruff mypy

# Run interactive notebooks without polluting global Python
uv run --with jupyter jupyter lab
# Or modern reactive Python notebooks (great for Git diffs!):
uvx marimo edit
```

> **Tip for Deep Learning (`PyTorch`):** When you reach Module 12, follow the official [uv PyTorch guide](https://docs.astral.sh/uv/guides/integration/pytorch/) to select CPU, CUDA (NVIDIA GPU), or macOS Apple Silicon (`mps`) wheels cleanly inside `pyproject.toml`.

---

## Using `uv` with Your Code Editor (VS Code / Cursor / Antigravity)

When you work inside a project folder that has a `.venv/`:
1. Open the Command Palette (`Cmd+Shift+P` on macOS, `Ctrl+Shift+P` on Windows/Linux).
2. Search for **`Python: Select Interpreter`**.
3. Pick the interpreter inside **`.venv/bin/python`** (macOS/Linux) or **`.venv\Scripts\python.exe`** (Windows).

This ensures autocomplete, type hints, and the editor's "Run" button use your project's `uv`-managed environment.

---

## Compatibility Note: If a Tutorial Tells You to Use `venv` or `pip`

If an external tutorial asks you to run `python -m venv .venv` and `pip install ...`, `uv` also includes a super-fast drop-in `pip` interface:

```bash
uv venv
source .venv/bin/activate      # macOS/Linux (.venv\Scripts\activate on Windows)
uv pip install requests
```

*(For your own projects, prefer `uv init`, `uv add`, and `uv run`—they manage `pyproject.toml` and `uv.lock` automatically.)*

> 📖 **Docs:** [The `pip` interface](https://docs.astral.sh/uv/pip/) & [Using environments](https://docs.astral.sh/uv/pip/environments/)

---

## Quick Reference Cheat Sheet

| Goal | Command |
| :--- | :--- |
| Check `uv` version | `uv --version` |
| Install Python | `uv python install` (or `uv python install 3.12`) |
| List Python versions | `uv python list` |
| Run a standalone script | `uv run script.py` |
| Start Python REPL | `uv run python` |
| Run script with temporary package | `uv run --with rich script.py` |
| Save dependency inside a script | `uv add --script script.py requests` |
| Create a new project | `uv init project-name` |
| Add a project dependency | `uv add package-name` |
| Add a dev dependency | `uv add --dev pytest` |
| Remove a dependency | `uv remove package-name` |
| Sync environment from lockfile | `uv sync` |
| Run tool without installing | `uvx ruff check .` |
| Install CLI tool globally | `uv tool install ruff` |

---

## Official Documentation Links

- **uv Documentation Home:** https://docs.astral.sh/uv/
- **Installation Guide:** https://docs.astral.sh/uv/getting-started/installation/
- **Installing & Managing Python:** https://docs.astral.sh/uv/guides/install-python/
- **Running Scripts:** https://docs.astral.sh/uv/guides/scripts/
- **Working on Projects:** https://docs.astral.sh/uv/guides/projects/
- **Using Tools (`uvx` / `uv tool`):** https://docs.astral.sh/uv/guides/tools/
- **Tools Concepts:** https://docs.astral.sh/uv/concepts/tools/
- **The `pip` Interface:** https://docs.astral.sh/uv/pip/
- **Using Environments (`uv venv`):** https://docs.astral.sh/uv/pip/environments/
- **Full CLI Command Reference:** https://docs.astral.sh/uv/reference/commands/
