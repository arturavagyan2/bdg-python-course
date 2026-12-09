# Lesson 15 · Run tests in real files

Copy practice-project into your own classwork/lesson-15 folder. Use that copy; calculator.subtract is deliberately wrong for D. Test files are incomplete. Defining test functions in a notebook does not run pytest.

## 1. Select the project environment
From your copied project folder on Ubuntu/macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -c "import sys; print(sys.executable)"
python -m pip install -r requirements.txt
python -m pytest --version
```
Windows PowerShell:
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -c "import sys; print(sys.executable)"
python -m pip install -r requirements.txt
python -m pytest --version
```
If activation is blocked, use `.venv/bin/python` on Ubuntu or `.venv\Scripts\python.exe` on Windows before `-m pip` / `-m pytest`. Do not change machine-wide execution policy. Select this interpreter in VS Code separately. A notebook can keep the already prepared Jupyter kernel; no fixture execution in the notebook is required.

## 2. Run the right thing
Start with the copied `check_a.py`: `python check_a.py`. Its assertion failure is intentional until you repair the expectation.

After writing B/C/D tests, run these in the terminal from the project root:
```bash
python -m pytest -q
python -m pytest test_calculator.py -q
python -m pytest test_calculator.py::test_divide_positive -q
python -m pytest --collect-only -q
```
Use **your actual test function name** for a node ID. pytest discovers `test_*.py` files and `test_*` functions. `check_a.py` is a separate assertion investigation, not a discovered test. `python test_calculator.py` may only define functions and exit. “No tests ran” is not a passing test suite. A collection/import error happens before a test body runs; check directory, interpreter and names. A failed assertion reports the comparison to investigate. An unexpected exception is a test failure too.

To run C tests in reverse order, give both node IDs: `python -m pytest test_contacts.py::test_original_phone test_contacts.py::test_change_phone -q` (substitute your names).

## 3. Demonstration folders
The instructor uses `demo/test_project/` for W2–W4 and `demo/broken/` for W5, in copies. From either copied folder, run `python -m pytest -q`. W5 intentionally fails before its fee function is repaired. These are worked examples, not practice answers.

## 4. If setup blocks you
Timebox setup help to five minutes. Continue A with ordinary Python assertions and plan B/C/E as input → expected value or exact exception → reason. Work alongside a partner with pytest and record that a local pytest run is pending. Do not claim a notebook definition or ordinary assert script proves fixture/discovery behavior. The instructor can prepare a local wheel cache or paired machine; no account or paid service is required. Return to real pytest when setup is available.

Git: inspect staged files, commit locally and push from your own repository. Do not commit .venv, caches or use website uploads as a substitute for Git authentication.
