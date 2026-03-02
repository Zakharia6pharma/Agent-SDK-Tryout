# 🤝 Contributing Guide — Hackathon Team

## Setup (First Time)

```bash
# 1. Clone the repo
git clone https://github.com/Zakharia6pharma/Agent-SDK-Tryout.git
cd Agent-SDK-Tryout

# 2. Switch to the integration branch
git checkout develop
git pull origin develop

# 3. Create your own feature branch
git checkout -b feature/<your-name>-<feature-name>
```

---

## Branch Rules

| Branch      | Purpose                              | Who merges?       |
|-------------|--------------------------------------|-------------------|
| `main`      | Stable, demo-ready code              | Team together     |
| `develop`   | Integration — all features land here | Via PR + 1 review |
| `feature/*` | Your individual work                 | You, then PR      |

**Never push directly to `main` or `develop`.**  
Always open a Pull Request from your feature branch → `develop`.

---

## Daily Flow

```bash
# Start of day
git checkout develop && git pull origin develop
git checkout -b feature/<your-name>-<what-you-are-building>

# End of work session
git add .
git commit -m "feat: describe what you did"
git push origin feature/<your-name>-<what-you-are-building>
# → Open PR on GitHub targeting develop
```

---

## Commit Messages

Format: `type: short description`

Types: `feat`, `fix`, `chore`, `docs`, `style`, `refactor`, `test`

---

## PR Checklist
- [ ] Branch targets `develop` (not `main`)
- [ ] At least 1 teammate has reviewed
- [ ] No unresolved conflicts
- [ ] Commit messages follow the convention

---

## Need Help?

Ping the team on Discord/Slack and sort it out together. We have limited time — communicate early!
