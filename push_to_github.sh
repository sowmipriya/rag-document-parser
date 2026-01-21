#!/bin/bash

# Script to push RAG project to GitHub
# Usage: ./push_to_github.sh <your-github-username> <repository-name>

if [ $# -lt 2 ]; then
    echo "Usage: $0 <github-username> <repository-name>"
    echo "Example: $0 yourusername rag-application"
    exit 1
fi

GITHUB_USER=$1
REPO_NAME=$2

echo "🚀 Pushing RAG project to GitHub..."
echo "Repository: https://github.com/$GITHUB_USER/$REPO_NAME"

# Check if remote already exists
if git remote get-url origin > /dev/null 2>&1; then
    echo "⚠️  Remote 'origin' already exists. Updating..."
    git remote set-url origin "https://github.com/$GITHUB_USER/$REPO_NAME.git"
else
    echo "➕ Adding remote repository..."
    git remote add origin "https://github.com/$GITHUB_USER/$REPO_NAME.git"
fi

# Push to GitHub
echo "📤 Pushing to GitHub..."
git branch -M main
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Successfully pushed to GitHub!"
    echo "🌐 View your repository at: https://github.com/$GITHUB_USER/$REPO_NAME"
else
    echo ""
    echo "❌ Failed to push. Make sure:"
    echo "   1. The repository exists on GitHub"
    echo "   2. You have push access"
    echo "   3. You're authenticated (use GitHub CLI or SSH keys)"
fi

