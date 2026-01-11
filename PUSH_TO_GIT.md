# Quick Guide: Push to Git Repository

## Fastest Method (Using GitHub CLI)

### 1. Install GitHub CLI
```bash
winget install GitHub.cli
```

### 2. Authenticate (Opens Chrome)
```bash
gh auth login
```
- Select: GitHub.com
- Select: HTTPS  
- Select: Login with a web browser
- Copy the code and press Enter
- Chrome will open → Paste code → Authorize

### 3. Initialize and Push
```bash
# Initialize git (if not done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Order Status Agent"

# Create repo on GitHub (via CLI)
gh repo create order-status-agent --public --source=. --remote=origin --push
```

That's it! Your code is now on GitHub.

---

## Alternative: Manual Method

### 1. Create Repository on GitHub
- Go to https://github.com/new
- Name: `order-status-agent`
- Click "Create repository"

### 2. Push Code
```bash
# Initialize (if needed)
git init

# Add files
git add .

# Commit
git commit -m "Initial commit: Order Status Agent"

# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/order-status-agent.git

# Push
git branch -M main
git push -u origin main
```

When prompted for credentials:
- **Username**: Your GitHub username
- **Password**: Use a Personal Access Token (not your password)
  - Create token: https://github.com/settings/tokens
  - Select `repo` scope
  - Copy and use as password

---

## Verify Push
```bash
# Check remote
git remote -v

# Check status
git status
```

Your code should now be at: `https://github.com/YOUR_USERNAME/order-status-agent`

