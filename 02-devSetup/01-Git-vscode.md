# VS Code Setup

This lab sets up the actual development loop:

```text
GitHub → Git → VS Code → AI Assistant
```

---

## 1. Check Git Setup

```bash
git --version
```

Setup Git identity if not present:

```bash
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

Then verify:

```bash
git config --global user.name
git config --global user.email
```

These should be the identity you actually want associated with your commits.

---

## 2. Connect Git to GitHub

You need to authenticate Git with GitHub so you can clone, pull, and push repositories.

Clone a repository using its HTTPS URL:

```bash
git clone https://github.com/<username>/<repository>.git
```

When GitHub asks for credentials, use your GitHub authentication method.

## 3. Clone a Repository

Clone a repository you have access to:

```bash
git clone <repository-url>
```

Enter the repository:

```bash
cd <repository>
```

Verify:

```bash
git remote -v
git status
```

You should see the GitHub repository as your remote.

---

### VS Code GHE setup


---
