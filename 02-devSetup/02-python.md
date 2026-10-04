# Python Setup

---

## Check Python

```bash
python --version
```

---

## Create a virtual environment:

```bash
python -m venv .venv
```

Activate it.

### Windows

```powershell
.venv\Scripts\activate
```

Your shell should now indicate that `.venv` is active.

---

## Install a Package


```bash
python -m pip install requests
```

---

## Create a Requirements File

```bash
python -m pip freeze > requirements.txt
```
