# Atlassian MCP Server Demo

## ✅ Your MCP Server is Successfully Configured!

**Server Status:** Running  
**Version:** 3.3.0  
**Transport:** STDIO  
**Configuration File:** `.vscode/mcp.json`

---

## Available MCP Tools

Your Atlassian MCP server provides the following tools for AI assistants like GitHub Copilot:

### 1. **List Projects** (`jira_list_projects`)
Get all Jira projects you have access to.

**Example usage in AI chat:**
```
"Show me all Jira projects"
"What projects are available?"
```

### 2. **Search Issues** (`jira_search_issues`)
Search for Jira issues using JQL (Jira Query Language).

**Example usage in AI chat:**
```
"Find all bugs assigned to me"
"Show open tickets in project VA"
"Search for high priority issues"
```

### 3. **Get Issue Details** (`jira_get_issue`)
Retrieve detailed information about a specific issue.

**Example usage in AI chat:**
```
"Get details for VA-11"
"Show me information about ticket LSA-123"
```

### 4. **Create Issue** (`jira_create_issue`)
Create a new Jira ticket.

**Example usage in AI chat:**
```
"Create a bug ticket in project VA about login issue"
"Add a new task to track API refactoring"
```

### 5. **Update Issue** (`jira_update_issue`)
Update an existing Jira issue.

**Example usage in AI chat:**
```
"Update VA-11 status to In Progress"
"Add a comment to ticket LSA-456"
```

### 6. **Get Development Info** (`jira_get_dev_info`)
Get commits, PRs, and branches linked to an issue.

**Example usage in AI chat:**
```
"Show me commits for VA-11"
"What pull requests are linked to this ticket?"
```

---

## Demo: Using the MCP Server

### Scenario 1: Quick Status Check
**You ask AI:** "What's happening in my Jira projects?"

**AI uses MCP to:**
1. Call `jira_list_projects` → Gets your projects
2. Call `jira_search_issues` with JQL: `assignee=currentUser() AND resolution=Unresolved`
3. Returns summary of your open tickets

---

### Scenario 2: Creating a Ticket from Code
**You ask AI:** "Create a ticket for the bug I just found in the authentication module"

**AI uses MCP to:**
1. Call `jira_create_issue` with:
   - Project: VA
   - Summary: "Bug in authentication module"
   - Description: Details from your context
   - Issue Type: Bug
2. Returns ticket link: `https://lamrc.atlassian.net/browse/VA-12`

---

### Scenario 3: Tracking Development Work
**You ask AI:** "What code changes are linked to VA-11?"

**AI uses MCP to:**
1. Call `jira_get_dev_info` for VA-11
2. Returns list of:
   - Commits
   - Pull requests
   - Branches

---

## How to Use with GitHub Copilot

1. **Reload VS Code** to ensure MCP server is connected
2. **Open GitHub Copilot Chat** (Ctrl+Shift+I or Cmd+Shift+I)
3. **Ask natural language questions** about Jira
4. Copilot will automatically use the MCP server tools

### Example Prompts:
- "List all my open Jira tickets"
- "Create a bug report for the login issue in project VA"
- "Show me details about ticket VA-11"
- "Search for all high-priority bugs in LSA project"
- "Update VA-11 to In Progress status"

---

## Configuration Details

Your MCP server is configured at:
```
.vscode/mcp.json
```

With these settings:
- **URL:** https://lamrc.atlassian.net
- **Email:** Ujwal.KonanurVinay@lamresearch.com
- **Authentication:** API Token (configured ✓)

---

## Projects Available
- **VA** - Vizglow Apps
- **DPGEIEN** - dpg_ei_engineering_general  
- **JTP** - Jira Software Template Project
- **JBTP** - Jira Business Template Project
- **LSA** - Lam 2300 Sensor Apps

---

## Next Steps

1. **Restart VS Code** if you haven't already
2. Try asking Copilot: "Show me all my Jira projects"
3. The MCP server will handle the request automatically!

---

## Troubleshooting

If the MCP server isn't responding:
1. Check that `.vscode/mcp.json` has correct credentials
2. Reload VS Code window (Ctrl+Shift+P → "Reload Window")
3. Check MCP server logs at: `C:\Users\KonanUj\.mcp\data\`

---

**🎉 Your Atlassian MCP Server is ready to use!**
