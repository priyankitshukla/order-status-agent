# Git Setup and Authentication Guide

## Step 1: Configure Git (If Not Done)

```bash
# Set your name and email
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

## Step 2: Initialize Git Repository (If Not Already Done)

```bash
# Check if git is initialized
git status

# If not initialized, run:
git init
```

## Step 3: Authenticate with GitHub/GitLab

### Option A: Using GitHub CLI (Recommended)

1. **Install GitHub CLI** (if not installed):
   - Download from: https://cli.github.com/
   - Or use: `winget install GitHub.cli` (Windows)

2. **Authenticate via Browser**:
   ```bash
   gh auth login
   ```
   - Select "GitHub.com"
   - Select "HTTPS"
   - Select "Login with a web browser"
   - Copy the code shown
   - Press Enter (Chrome will open)
   - Paste the code in the browser
   - Authorize the application

3. **Verify Authentication**:
   ```bash
   gh auth status
   ```

### Option B: Using Personal Access Token (PAT)

1. **Create a Personal Access Token**:
   - Go to GitHub.com → Settings → Developer settings → Personal access tokens → Tokens (classic)
   - Click "Generate new token (classic)"
   - Give it a name (e.g., "Order Status Agent")
   - Select scopes: `repo` (full control of private repositories)
   - Click "Generate token"
   - **Copy the token immediately** (you won't see it again!)

2. **Use Token for Authentication**:
   ```bash
   # When pushing, use token as password
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   # Username: your_github_username
   # Password: paste_your_token_here
   ```

3. **Or Store Credentials** (Windows):
   ```bash
   # Git Credential Manager will prompt you
   git config --global credential.helper manager-core
   ```

### Option C: Using SSH Keys

1. **Generate SSH Key** (if you don't have one):
   ```bash
   ssh-keygen -t ed25519 -C "your.email@example.com"
   # Press Enter to accept default location
   # Enter a passphrase (optional but recommended)
   ```

2. **Add SSH Key to GitHub**:
   ```bash
   # Copy your public key
   cat ~/.ssh/id_ed25519.pub
   # Or on Windows:
   type %USERPROFILE%\.ssh\id_ed25519.pub
   ```
   - Go to GitHub.com → Settings → SSH and GPG keys
   - Click "New SSH key"
   - Paste your public key
   - Click "Add SSH key"

3. **Use SSH URL for Remote**:
   ```bash
   git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO.git
   ```

## Step 4: Add Files and Commit

```bash
# Add all files
git add .

# Check what will be committed
git status

# Commit
git commit -m "Initial commit: Order Status Agent with Ollama integration"
```

## Step 5: Create Repository on GitHub/GitLab

1. **Go to GitHub.com** (or GitLab.com)
2. Click "New repository" (or "+" → "New repository")
3. Name it: `order-status-agent` (or your preferred name)
4. Choose Public or Private
5. **DO NOT** initialize with README (we already have one)
6. Click "Create repository"

## Step 6: Push to Remote

```bash
# Add remote (replace with your repo URL)
git remote add origin https://github.com/YOUR_USERNAME/order-status-agent.git

# Or if using SSH:
# git remote add origin git@github.com:YOUR_USERNAME/order-status-agent.git

# Push to main branch
git branch -M main
git push -u origin main
```

## Troubleshooting

### Authentication Failed

**If using HTTPS and getting authentication errors:**

1. **Clear stored credentials** (Windows):
   ```bash
   # Open Credential Manager
   # Windows Key → Search "Credential Manager"
   # Go to "Windows Credentials"
   # Find "git:https://github.com"
   # Remove it
   ```

2. **Use Personal Access Token**:
   - Create a token (see Option B above)
   - Use token as password when pushing

### Permission Denied

- Make sure you have write access to the repository
- Check that you're using the correct username
- Verify your SSH key is added to GitHub (if using SSH)

### Remote Already Exists

```bash
# Check current remote
git remote -v

# Remove existing remote
git remote remove origin

# Add new remote
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
```

## Quick Commands Summary

```bash
# 1. Configure Git
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# 2. Initialize (if needed)
git init

# 3. Add files
git add .

# 4. Commit
git commit -m "Initial commit: Order Status Agent"

# 5. Add remote
git remote add origin https://github.com/YOUR_USERNAME/order-status-agent.git

# 6. Push
git branch -M main
git push -u origin main
```

## Important Notes

- **Never commit `.env` file** - It's in `.gitignore` for security
- **Never commit API keys** - Use environment variables
- **Review files before committing** - Use `git status` to see what will be committed

