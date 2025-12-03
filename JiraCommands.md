# Jira Commands for Your Dashboard

## Your Atlassian MCP Server is configured ✓

**Atlassian URL:** https://lamrc.atlassian.net  
**Account:** Ujwal Konanur Vinay (ujwal.konanurvinay@lamresearch.com)

---

## Working PowerShell Commands

### 1. Test Your Authentication
```powershell
$headers = @{Authorization = "Basic " + [Convert]::ToBase64String([Text.Encoding]::ASCII.GetBytes("Ujwal.KonanurVinay@lamresearch.com:YOUR_TOKEN"))}
Invoke-RestMethod -Uri "https://lamrc.atlassian.net/rest/api/3/myself" -Headers $headers -Method Get
```

### 2. Get All Projects
```powershell
$headers = @{Authorization = "Basic " + [Convert]::ToBase64String([Text.Encoding]::ASCII.GetBytes("Ujwal.KonanurVinay@lamresearch.com:YOUR_TOKEN"))}
Invoke-RestMethod -Uri "https://lamrc.atlassian.net/rest/api/3/project" -Headers $headers -Method Get | Select-Object key, name | Format-Table
```

### 3. Create a Jira Ticket
```powershell
$headers = @{Authorization = "Basic " + [Convert]::ToBase64String([Text.Encoding]::ASCII.GetBytes("Ujwal.KonanurVinay@lamresearch.com:YOUR_TOKEN")); "Content-Type" = "application/json"}
$body = @{
    fields = @{
        project = @{key = "VA"}
        summary = "Your ticket summary"
        description = @{
            type = "doc"
            version = 1
            content = @(@{
                type = "paragraph"
                content = @(@{type = "text"; text = "Your description here"})
            })
        }
        issuetype = @{name = "Task"}
    }
} | ConvertTo-Json -Depth 10
$result = Invoke-RestMethod -Uri "https://lamrc.atlassian.net/rest/api/3/issue" -Headers $headers -Method Post -Body $body
Write-Host "Created: https://lamrc.atlassian.net/browse/$($result.key)"
```

### 4. Get Confluence Page
```powershell
$headers = @{Authorization = "Basic " + [Convert]::ToBase64String([Text.Encoding]::ASCII.GetBytes("Ujwal.KonanurVinay@lamresearch.com:YOUR_TOKEN"))}
$page = Invoke-RestMethod -Uri "https://lamrc.atlassian.net/wiki/api/v2/pages/PAGE_ID?body-format=storage" -Headers $headers -Method Get
$page.body.storage.value
```

---

## Available Projects
- **VA** - Vizglow Apps
- **DPGEIEN** - dpg_ei_engineering_general
- **JTP** - Jira Software Template Project
- **JBTP** - Jira Business Template Project
- **LSA** - Lam 2300 Sensor Apps

---

## Note About Search Endpoint

The `/rest/api/3/search` endpoint is returning a 410 Gone error on your Atlassian instance. This could mean:
1. Your organization has restricted this endpoint
2. You need different permissions to access it
3. The endpoint has been deprecated on your instance

You can access Jira issues directly via web: https://lamrc.atlassian.net/jira/for-you

---

## Recent Activity
- ✓ Successfully created ticket **VA-11**: https://lamrc.atlassian.net/browse/VA-11
- ✓ Successfully accessed Confluence page about ESI config files
