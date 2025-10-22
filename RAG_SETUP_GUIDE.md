# Complete Local RAG Setup Guide for Claude Code

This guide will help you set up a fully local, free RAG (Retrieval Augmented Generation) system for Claude Code using open-source tools.

## What You'll Need

### Required Programs (All Free & Open Source)
1. **Docker** - Container platform for running Milvus
2. **Node.js & npm** - For installing MCP servers
3. **Ollama** - Local LLM and embedding model runner
4. **Milvus** - Vector database (runs in Docker)
5. **Claude Context MCP Server** - Bridge between Claude Code and RAG

---

## Step-by-Step Installation

### Step 1: Install Docker

**For Ubuntu/Debian:**
```bash
# Update package index
sudo apt-get update

# Install dependencies
sudo apt-get install ca-certificates curl gnupg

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
sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# Verify installation
docker --version
```

**For other systems:**
- Visit https://docs.docker.com/get-docker/

### Step 2: Install Node.js & npm

**For Ubuntu/Debian:**
```bash
# Install Node.js 20.x
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt-get install -y nodejs

# Verify installation
node --version
npm --version
```

**For other systems:**
- Visit https://nodejs.org/

### Step 3: Install Ollama

```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Verify installation
ollama --version

# Pull an embedding model (nomic-embed-text is recommended)
ollama pull nomic-embed-text

# Test the model
ollama list
```

**Alternative embedding models:**
- `ollama pull mxbai-embed-large` - Higher quality, larger size
- `ollama pull all-minilm` - Smaller, faster

### Step 4: Install Milvus (Vector Database)

**Option A: Milvus Lite (Recommended for getting started)**
```bash
# Install Milvus Lite via pip
sudo apt-get install python3-pip
pip3 install pymilvus milvus

# Milvus Lite runs in-process, no separate server needed
```

**Option B: Milvus Standalone (Full featured)**
```bash
# Create a directory for Milvus
mkdir -p ~/milvus
cd ~/milvus

# Download docker-compose.yml
wget https://github.com/milvus-io/milvus/releases/download/v2.3.3/milvus-standalone-docker-compose.yml -O docker-compose.yml

# Start Milvus
sudo docker compose up -d

# Check status
sudo docker compose ps

# Verify Milvus is running (should see milvus-standalone, milvus-etcd, milvus-minio)
```

**Verify Milvus:**
```bash
# Check if Milvus is accepting connections
curl http://localhost:19530/healthz
# Should return: OK
```

### Step 5: Install Claude Context MCP Server

```bash
# Install globally via npm
npm install -g @zilliztech/claude-context

# Verify installation
claude-context --version
```

### Step 6: Configure Claude Context

Create a configuration file for the MCP server:

```bash
# Create config directory
mkdir -p ~/.config/claude-code/mcp

# Create configuration file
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
        "VECTOR_DB": "milvus",
        "MILVUS_ADDRESS": "localhost:19530"
      }
    }
  }
}
EOF
```

**For Milvus Lite, use this configuration instead:**
```json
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
```

### Step 7: Add MCP Server to Claude Code

```bash
# Add the MCP server to Claude Code
claude mcp add claude-context

# Or manually add to Claude Code config
# The config file is typically at: ~/.config/claude-code/config.json
```

### Step 8: Index Your Codebase

```bash
# Navigate to your project directory
cd /home/user/Bayesian_Calculator

# Initialize RAG for this project
claude-context index .

# This will:
# - Scan your codebase
# - Generate embeddings using Ollama
# - Store vectors in Milvus
# - Create a searchable index
```

---

## Verification & Testing

### Test 1: Check All Services

```bash
# Check Ollama
ollama list
# Should show nomic-embed-text

# Check Milvus
curl http://localhost:19530/healthz
# Should return: OK

# Check Docker containers (if using Milvus Standalone)
sudo docker ps
# Should show milvus containers running
```

### Test 2: Test Embedding Generation

```bash
# Test Ollama embedding
curl http://localhost:11434/api/embeddings -d '{
  "model": "nomic-embed-text",
  "prompt": "test embedding"
}'
# Should return a JSON with embedding vector
```

### Test 3: Use in Claude Code

Start Claude Code and try a semantic search:
```bash
# In your terminal
claude

# Then ask Claude:
# "Search for functions related to probability calculations"
# Claude should now use semantic search via the MCP server
```

---

## How It Works

1. **You ask Claude Code a question** about your codebase
2. **Claude Code calls the MCP server** (claude-context)
3. **MCP server generates embeddings** using Ollama (local)
4. **Embeddings are compared** against indexed code in Milvus
5. **Most relevant code is retrieved** semantically
6. **Claude Code gets better context** with fewer tokens

---

## Troubleshooting

### Ollama Issues
```bash
# Check if Ollama service is running
systemctl status ollama

# Start Ollama if needed
systemctl start ollama

# View Ollama logs
journalctl -u ollama -f
```

### Milvus Issues
```bash
# Check Milvus logs
sudo docker compose logs milvus-standalone

# Restart Milvus
sudo docker compose restart

# Stop and remove all containers
sudo docker compose down
```

### Permission Issues
```bash
# Add user to docker group
sudo usermod -aG docker $USER

# Log out and back in for changes to take effect
```

### MCP Server Issues
```bash
# Check Claude Code MCP config
cat ~/.config/claude-code/config.json

# View MCP server logs
claude mcp logs claude-context
```

---

## Resource Usage

**Typical resource consumption:**
- **Ollama** (nomic-embed-text): ~500MB RAM
- **Milvus Standalone**: ~2GB RAM + ~1GB disk
- **Milvus Lite**: ~100MB RAM + minimal disk
- **Total**: 2.5-3GB RAM for full setup, <1GB for lite setup

---

## Benefits vs Traditional Grep

| Feature | Grep (Default) | RAG (This Setup) |
|---------|---------------|------------------|
| Search Type | String matching | Semantic search |
| Token Usage | High | 40% reduction |
| Understands | Exact matches | Meaning & context |
| Speed | Fast | Fast (after indexing) |
| Cost | Free | Free (local) |
| Accuracy | Good for exact | Better for concepts |

---

## Next Steps

1. Index your codebase: `claude-context index .`
2. Try semantic queries in Claude Code
3. Monitor token usage reduction
4. Consider upgrading to larger embedding models for better accuracy

---

## Additional Resources

- **Ollama Models**: https://ollama.com/library
- **Milvus Docs**: https://milvus.io/docs
- **Claude Context**: https://github.com/zilliztech/claude-context
- **MCP Protocol**: https://modelcontextprotocol.io/

---

## Alternative: Simplified Setup with MemoryMesh

If the above is too complex, consider **MemoryMesh** (simpler, all-in-one):

```bash
npm install -g memorymesh
memorymesh init
claude mcp add memorymesh
```

Less configurable but works out of the box with local embeddings.
