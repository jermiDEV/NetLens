# Contributing to NetLens

Thanks for your interest in the project. NetLens is a tool for authorized network auditing, so every change must preserve that boundary.

## Reporting a bug

1. Make sure the issue reproduces on the latest version.
2. Open an issue using the **Bug report** template and include:
   - Windows, Python and NetLens versions (`venv\Scripts\python.exe __main__.py --version`);
   - the selected network interface and subnet/target;
   - reproduction steps and expected result;
   - console output or traceback, if the application crashed.

Do not publish real MAC addresses, internal IPs or traffic data unless they are essential to reproduce the problem.

## Proposing an idea

Use the **Feature request** template. Describe the auditing task you need to solve, not only the implementation you have in mind. Explain which workflow it improves.

## Development

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Checks to run before a pull request:

```powershell
venv\Scripts\python.exe -m compileall -q core ui __main__.py
venv\Scripts\python.exe __main__.py --version
venv\Scripts\python.exe __main__.py --help
git diff --check
```

Guidelines:

- Keep one topic per pull request so changes stay reviewable.
- Localize public strings in `ui/i18n.py`.
- Define themes and palettes in `ui/theme.py`; the graph follows via `applyTheme()` in `ui/assets/graph.html`.
- Change the version only in `core/version.py`.
- Justify every new dependency in `requirements.txt`.
- Workers must not crash the app when nmap is missing or XML is malformed.

## Pull request

- Write a short description: what changed and why.
- Link the related issue, if there is one.
- Add a screenshot if the interface changed.
- Make sure `git status` contains no temporary files, logs or personal settings.

## Security

Do not report vulnerabilities in public issues. Follow [SECURITY.md](SECURITY.md).
