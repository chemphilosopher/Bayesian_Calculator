# Quick Start: Local RAG for Claude Code

## TL;DR - 5 Minute Setup

Your system already has:
- ✓ Node.js v22.20.0
- ✓ npm 10.9.3
- ✓ Python 3.11.14

You need to install:
- Docker
- Ollama
- Milvus Lite
- Claude Context MCP server

---

## Fastest Way to Install Everything

```bash
# Run the automated installation script
cd /home/user/Bayesian_Calculator
./install-rag.sh
```

This script will install everything automatically!

---

## Manual Installation (if script doesn't work)

### 1. Install Docker (5 minutes)
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER
```

### 2. Install Ollama (2 minutes)
```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull nomic-embed-text
```

### 3. Install Milvus Lite (1 minute)
```bash
pip3 install --user pymilvus
```

### 4. Install Claude Context (1 minute)
```bash
npm install -g @zilliztech/claude-context
```

### 5. Configure (1 minute)
```bash
mkdir -p ~/.config/claude-code/mcp

cat > ~/.config/claude-code/mcp/claude-context.json <<'EOF'
{
  "mcpServers": {
    "claude-context": {
      "command": "claude-context",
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
```

---

## Usage

### Index Your Codebase
```bash
cd /home/user/Bayesian_Calculator
claude-context index .
```

### Add to Claude Code
```bash
claude mcp add claude-context
```

### Test It
```bash
# Start Claude Code
claude

# Ask semantic questions like:
# "Find all functions that calculate probabilities"
# "Show me code related to Bayesian inference"
# "Where is the main calculation logic?"
```

---

## What This Gets You

**Before (Grep):**
- Only finds exact text matches
- "calculate" won't find "computation"
- High token usage

**After (RAG):**
- Understands meaning and context
- "calculate" finds "compute", "process", "determine"
- 40% fewer tokens used
- Better, more relevant code retrieval

---

## Troubleshooting

### Ollama not running?
```bash
systemctl start ollama
```

### Check if everything is working:
```bash
# Test Ollama
ollama list

# Test embedding generation
curl http://localhost:11434/api/embeddings -d '{
  "model": "nomic-embed-text",
  "prompt": "test"
}'
```

### View logs:
```bash
# Ollama logs
journalctl -u ollama -f

# Claude Code MCP logs
claude mcp logs claude-context
```

---

## Disk Space Requirements

- Docker: ~500MB
- Ollama: ~300MB
- nomic-embed-text model: ~274MB
- Milvus Lite: ~50MB
- **Total: ~1.1GB**

---

## RAM Requirements

- Ollama (nomic-embed-text): ~500MB
- Milvus Lite: ~100MB
- **Total: ~600MB additional RAM**

---

## Free vs Paid Options

| Component | Free Option | Paid Option |
|-----------|-------------|-------------|
| Embeddings | Ollama (local) | OpenAI API |
| Vector DB | Milvus Lite | Zilliz Cloud |
| Compute | Your machine | Cloud hosting |
| **Cost** | **$0/month** | $10-50/month |

You're using the 100% free setup!

---

## Next Steps After Setup

1. **Index this project**: `claude-context index .`
2. **Try semantic search** in Claude Code
3. **Monitor token savings** in usage reports
4. **Experiment with queries** to see better context retrieval

For detailed information, see: `RAG_SETUP_GUIDE.md`
