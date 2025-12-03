# Setup Guide

## Prerequisites
- Node.js installed
- Python 3.8+ installed
- Atlassian account with API access

## Step 1: Generate Atlassian API Token
1. Go to https://id.atlassian.com/manage-profile/security/api-tokens
2. Click "Create API token"
3. Give it a name (e.g., "VS Code MCP Server")
4. Copy the generated token - you'll need it for configuration

## Step 2: Configure Environment Variables

### Option A: Using .env file (Recommended)
1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your credentials:
   ```
   ATLASSIAN_URL=https://your-company.atlassian.net
   ATLASSIAN_EMAIL=your-email@example.com
   ATLASSIAN_API_TOKEN=your_token_here
   ```

### Option B: Using system environment variables
Set these environment variables in your system:
- `ATLASSIAN_URL`
- `ATLASSIAN_EMAIL`
- `ATLASSIAN_API_TOKEN`

## Step 3: Configure MCP Server

1. Copy the example config:
   ```bash
   cp .vscode/mcp.json.example .vscode/mcp.json
   ```

2. Edit `.vscode/mcp.json` and update:
   - Node.js path (if different)
   - MCP server package path
   - Your Atlassian credentials in the `env` section

## Step 4: Install Python Dependencies

```bash
pip install -r requirements.txt
```

## Step 5: Test the Setup

### Test Confluence Query:
```bash
python confluence_query.py
```

### Test Jira Connection:
Use PowerShell to verify credentials work.

## Step 6: Restart VS Code
Reload VS Code window to load the MCP server configuration.

## Security Notes

⚠️ **IMPORTANT**: Never commit files containing API tokens!

The following files are gitignored:
- `.env`
- `.vscode/mcp.json`

Always use the `.example` files as templates and keep your credentials local.
