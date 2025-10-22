#!/bin/bash
# Quick installation script for Local RAG with Claude Code
# This script installs all required components for a free, local RAG setup

set -e  # Exit on error

echo "==========================================="
echo "Local RAG Setup for Claude Code"
echo "==========================================="
echo ""

# Check what's already installed
echo "Checking existing installations..."
echo ""

# Check Node.js
if command -v node &> /dev/null; then
    echo "✓ Node.js $(node --version) - Already installed"
else
    echo "✗ Node.js - Not installed"
    echo "  Please install Node.js first: https://nodejs.org/"
    exit 1
fi

# Check npm
if command -v npm &> /dev/null; then
    echo "✓ npm $(npm --version) - Already installed"
else
    echo "✗ npm - Not installed"
    exit 1
fi

# Check Python
if command -v python3 &> /dev/null; then
    echo "✓ Python $(python3 --version) - Already installed"
else
    echo "✗ Python3 - Not installed"
    exit 1
fi

echo ""
echo "-------------------------------------------"
echo "Step 1: Installing Docker"
echo "-------------------------------------------"

if command -v docker &> /dev/null; then
    echo "✓ Docker $(docker --version) - Already installed"
else
    echo "Installing Docker..."

    # Update package index
    sudo apt-get update

    # Install dependencies
    sudo apt-get install -y ca-certificates curl gnupg

    # Add Docker's official GPG key
    sudo install -m 0755 -d /etc/apt/keyrings
    curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
    sudo chmod a+r /etc/apt/keyrings/docker.gpg

    # Set up the repository
    echo \
      "deb [arch="$(dpkg --print-architecture)" signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
      "$(. /etc/os-release && echo "$VERSION_CODENAME")" stable" | \
      sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

    # Install Docker
    sudo apt-get update
    sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

    # Add current user to docker group
    sudo usermod -aG docker $USER

    echo "✓ Docker installed successfully"
    echo "  NOTE: You may need to log out and back in for docker group permissions"
fi

echo ""
echo "-------------------------------------------"
echo "Step 2: Installing Ollama"
echo "-------------------------------------------"

if command -v ollama &> /dev/null; then
    echo "✓ Ollama $(ollama --version) - Already installed"
else
    echo "Installing Ollama..."
    curl -fsSL https://ollama.com/install.sh | sh
    echo "✓ Ollama installed successfully"
fi

echo ""
echo "-------------------------------------------"
echo "Step 3: Pulling Embedding Model"
echo "-------------------------------------------"

echo "Pulling nomic-embed-text model (this may take a few minutes)..."
ollama pull nomic-embed-text
echo "✓ Embedding model downloaded"

echo ""
echo "-------------------------------------------"
echo "Step 4: Installing Milvus Lite"
echo "-------------------------------------------"

echo "Installing pymilvus (Milvus Lite)..."
pip3 install --user pymilvus
echo "✓ Milvus Lite installed"

echo ""
echo "-------------------------------------------"
echo "Step 5: Installing Claude Context MCP"
echo "-------------------------------------------"

if npm list -g @zilliztech/claude-context &> /dev/null; then
    echo "✓ Claude Context - Already installed"
else
    echo "Installing Claude Context MCP server..."
    npm install -g @zilliztech/claude-context
    echo "✓ Claude Context installed"
fi

echo ""
echo "-------------------------------------------"
echo "Step 6: Creating Configuration"
echo "-------------------------------------------"

# Create config directory
mkdir -p ~/.config/claude-code/mcp

# Create configuration file for Milvus Lite
cat > ~/.config/claude-code/mcp/claude-context.json <<'EOF'
{
  "mcpServers": {
    "claude-context": {
      "command": "claude-context",
      "args": [],
      "env": {
        "EMBEDDING_PROVIDER": "ollama",
        "OLLAMA_BASE_URL": "http://localhost:11434",
        "OLLAMA_MODEL": "nomic-embed-text",
        "VECTOR_DB": "milvus-lite",
        "MILVUS_LITE_PATH": "~/.cache/claude-context/milvus.db"
      }
    }
  }
}
EOF

echo "✓ Configuration file created at ~/.config/claude-code/mcp/claude-context.json"

echo ""
echo "==========================================="
echo "Installation Complete!"
echo "==========================================="
echo ""
echo "Next steps:"
echo "1. Start Ollama service (if not running):"
echo "   systemctl start ollama"
echo ""
echo "2. Index your codebase:"
echo "   cd /home/user/Bayesian_Calculator"
echo "   claude-context index ."
echo ""
echo "3. Add MCP server to Claude Code:"
echo "   claude mcp add claude-context"
echo ""
echo "4. Start using Claude Code with semantic search!"
echo ""
echo "For troubleshooting, see: RAG_SETUP_GUIDE.md"
echo ""
