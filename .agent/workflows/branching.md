---
description: Git branching strategy and daily workflow for the 3-person hackathon team
---

# 🌿 Hackathon Branching Strategy

## Branch Structure

```
main          ← production-ready code (protected, only merge from develop at milestones)
  └── develop ← integration branch (all features merge here for testing)
        ├── feature/teammate1-<feature-name>
        ├── feature/teammate2-<feature-name>
        └── feature/zakhar-<feature-name>
```

### Branch Naming Convention
- `feature/<your-name>-<short-description>` → new feature
- `fix/<your-name>-<short-description>` → bug fix
- `chore/<your-name>-<short-description>` → setup, config, docs

Examples:
- `feature/zakhar-agent-orchestrator`
- `feature/teammate1-ui-dashboard`
- `fix/teammate2-api-timeout`

---

## Daily Workflow

### 1. Start your day — sync with develop
```bash
git checkout develop
git pull origin develop
git checkout -b feature/<your-name>-<feature-name>
```

### 2. Work on your feature
```bash
# Code, code, code...
git add .
git commit -m "feat: short description of what you did"
git push origin feature/<your-name>-<feature-name>
```

### 3. Open a Pull Request to `develop`
- Go to GitHub → Pull Requests → New PR
- **Base:** `develop`  ←  **Compare:** `feature/your-branch`
- Get at least **1 teammate to review** before merging

### 4. After PR is merged — clean up
```bash
git checkout develop
git pull origin develop
git branch -d feature/<your-name>-<feature-name>
```

---

## Commit Message Convention

Use this format: `type: short message`

| Type     | When to use                        |
|----------|------------------------------------|
| `feat`   | New feature                        |
| `fix`    | Bug fix                            |
| `chore`  | Config, setup, tooling             |
| `docs`   | README, comments, documentation    |
| `style`  | Formatting, whitespace             |
| `refactor` | Code restructure, no new feature |
| `test`   | Adding or fixing tests             |

Examples:
- `feat: add agent orchestrator for tool routing`
- `fix: resolve timeout on Gemini API call`
- `docs: update README with setup instructions`

---

## Merging to `main`

Only merge `develop` → `main` at milestone checkpoints (e.g. end of a demo session):

```bash
git checkout main
git merge develop --no-ff -m "release: hackathon checkpoint v1"
git push origin main
```

---

## Conflict Resolution

If you hit a merge conflict:
1. `git pull origin develop` on your feature branch
2. Fix the conflicts in the affected files
3. `git add .` → `git commit -m "fix: resolve merge conflict"`
4. Push again — the PR updates automatically

**Golden rule:** Pull from `develop` before starting new work every single time.

---

## Quick Reference

```bash
# See all branches
git branch -a

# Switch branch
git checkout <branch-name>

# Create + switch to new branch
git checkout -b feature/<your-name>-<feature>

# Sync your branch with latest develop
git fetch origin
git rebase origin/develop

# Stash work-in-progress before switching
git stash
git stash pop
```
