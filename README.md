# Banking Management System in Python

A CLI-based banking management system that encrypts sensitive account data
using symmetric encryption (`cryptography.fernet`).

## Features

- Create accounts with custom PINs and generated account numbers
- Log in with PIN verification
- Deposit, withdraw, and transfer funds
- View account details and transaction history
- Encrypt PINs and transaction history on disk

The application stores its local database in `db.json` and automatically
creates the encryption key in `secret.key`. Both files are written to the
current working directory and are excluded from Git.

## Requirements

- Python 3.9 or newer

## Install and run

Install the published package from PyPI:

```powershell
python -m pip install bank-management-system-cli
bank-management-system
```

For development from a cloned repository:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
bank-management-system
```

The source checkout also supports `python main.py` and, after installation,
`python -m bank_management_system`.

## Build distributions for PyPI

Build a source distribution and wheel from a clean checkout:

```powershell
python -m pip install --upgrade build twine
python -m build
python -m twine check dist\bank_management_system_cli-0.1.0-py3-none-any.whl dist\bank_management_system_cli-0.1.0.tar.gz
```

The generated `.tar.gz` source distribution and `.whl` wheel will be in
`dist/`. Upload them to PyPI with:

```powershell
python -m twine upload dist\bank_management_system_cli-0.1.0-py3-none-any.whl dist\bank_management_system_cli-0.1.0.tar.gz
```

Twine will prompt for credentials. For API-token authentication, use
`__token__` as the username and the PyPI token (including its `pypi-` prefix)
as the password. Package names on PyPI are global, so change `project.name` in
`pyproject.toml` before the first release if `bank-management-system-cli` is
already taken.

## Build a standalone executable

PyInstaller builds for the operating system on which it runs. On Windows,
install the development tools and build the single-file executable with:

```powershell
python -m pip install -e ".[dev]"
python -m PyInstaller --onefile --name bank-management-system --paths src main.py
```

The result is `dist\bank-management-system.exe`. Test it before publishing:

```powershell
.\dist\bank-management-system.exe
```

For Linux or macOS, run the same PyInstaller command on that operating system;
the output will be `dist/bank-management-system` without the `.exe` suffix.

## Publish a GitHub Release

After committing the release and installing the GitHub CLI, create and push a
version tag, then create the release and attach the executable:

```powershell
gh auth login
git tag -a v0.1.0 -m "Release v0.1.0"
git push origin v0.1.0
gh release create v0.1.0 .\dist\bank-management-system.exe --title "v0.1.0" --generate-notes
```

Alternatively, open the repository's **Releases** page on GitHub, choose
**Draft a new release**, select or create the `v0.1.0` tag, upload the file
from `dist/`, add release notes, and publish the release.
