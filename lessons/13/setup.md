# Project environment guide
Run these in a terminal, in your own copy of the task folder. Not in a Python cell or at the `>>>` prompt. Python 3.12+ is the class version. No paid account is needed. A/B/C share one A folder; E is a new project folder. Do not run commands in the course source or an existing homework environment.

## 1 · Choose the base Python
Linux/macOS: `python3 --version`. Windows: `py -3 --version`. If the reported version is below 3.12, ask for the prepared class interpreter. For example, use `python3.12` or `py -3.12` when that version is installed. A new environment uses the Python that creates it; it does not download a newer Python.
Run `python3 env_info.py` (Windows: `py -3 env_info.py`) before creation. Record the path and Boolean. If it is already an environment, record that instead of claiming it is the base Python.

## 2 · Create and activate
From the copied A folder (the one containing env_info.py):

Linux/macOS, bash or zsh:
```bash
python3 -m venv .venv
source .venv/bin/activate
```
Windows PowerShell:
```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```
Windows Command Prompt:
```bat
py -3 -m venv .venv
.venv\Scripts\activate.bat
```
Creation writes local environment files. Activation changes command lookup in this terminal. It does not switch an open notebook kernel or every terminal.

## 3 · Verify, select, deactivate
After activation, all systems:
```bash
python env_info.py
python -m pip --version
deactivate
```
The path should be in this A/.venv and the Boolean True. pip should also point inside .venv. Deactivate does not delete anything. Run without activation: Linux/macOS `.venv/bin/python env_info.py`; PowerShell `.\.venv\Scripts\python.exe env_info.py`; Command Prompt `.venv\Scripts\python.exe env_info.py`.

VS Code: Command Palette → **Python: Select Interpreter** → choose this folder’s .venv executable, or Enter interpreter path. Reopen a terminal and verify; do not assume an existing terminal changed. The notebook kernel selector is separate. Keep your prepared Jupyter kernel for the workbook; use the terminal project Python for package scripts. Installing ipykernel into each small environment is not required for these tasks.

## 4 · Install, inspect, update, remove
Activate A/.venv again with the command above. Copy B/format_counts.py here. Use only this disposable class environment:
```bash
python -m pip install humanize==4.12.0
python -m pip show humanize
python -m pip install --upgrade humanize==4.13.0
python -m pip show humanize
python -m pip uninstall -y humanize
python -m pip show humanize
python -m pip install humanize==4.13.0
python format_counts.py
```
The middle show after uninstall intentionally reports the package missing (a non-zero exit), not a failed classroom installation. Reinstall before continuing. 4.13.0 is a fixed classroom version, not a claim about the latest release. Pinning makes everyone’s experiment comparable. intcomma returns formatted text; import alone does not run your report. Do not use sudo or change the system Python to fix this exercise.

## 5 · Record and recreate
With only humanize installed in A/.venv:
```bash
python -m pip freeze > requirements.txt
deactivate
```
Open requirements.txt in the editor. Expect `humanize==4.13.0`; investigate extra dependencies rather than freezing the large Jupyter tool environment. `>` replaces the named file. Create `.venv-copy` using the same creation command as §2, replacing only the directory name. Activate `.venv-copy` with its OS-specific activation command. Then:
```bash
python -m pip install -r requirements.txt
python format_counts.py
python -m pip show humanize
```
The outputs must match your first environment. requirements.txt is a package snapshot, not Python itself, your source, or a guarantee of identical operating systems. Keep Python 3.12+ and the run commands in README.md. Recreate environments; do not move or commit their folders.

## 6 · Practical fallbacks
- **PowerShell blocks activation:** use Command Prompt activation or the explicit `.\.venv\Scripts\python.exe` path for both the program and `-m pip`. You do not need to change machine security policy.
- **Linux says ensurepip/venv unavailable:** save the exact message and ask for instructor help with the OS package. Do not run administrator installation during the coding block. Use a prepared disposable environment or pair for the command steps; make predictions independently and rerun yourself later.
- **Offline:** instructor can provide wheels for humanize 4.12.0 and 4.13.0. Replace an install with `python -m pip install --no-index --find-links /path/to/wheels humanize==4.13.0` (quote paths with spaces). Use 4.12.0 for the first install; retain `--upgrade` for the version change. To restore requirements offline use `python -m pip install --no-index --find-links /path/to/wheels -r requirements.txt`. Ask for the actual wheel folder; it is not included in the student project. Alternatively pair for the package step while writing the pure-Python accumulation locally, then verify the real dependency later. Do not claim an offline draft passed installation.
- **Import fails after installation:** compare `python -m pip --version`, `python -m pip show humanize`, and the Python path from env_info.py. Check for a local humanize.py. Do not install random similarly named packages.
- **Git/auth blocked:** save locally, commit using Git, fix authentication separately. A website upload does not replace push. Check `git status` and `git diff --cached --name-only`; no .venv or .venv-copy belongs in the commit.
