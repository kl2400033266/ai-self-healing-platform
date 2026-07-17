import os
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_REPO = os.getenv("GITHUB_REPO")

def create_github_issue(analysis, alert_name, namespace, pod_name):
    """Create a GitHub issue for the detected incident"""
    
    if not GITHUB_TOKEN or not GITHUB_REPO:
        return {"status": "error", "message": "GitHub credentials not configured"}
    
    try:
        # Parse repo owner and name
        repo_parts = GITHUB_REPO.split("/")
        if len(repo_parts) != 2:
            return {"status": "error", "message": "Invalid GITHUB_REPO format"}
        
        owner, repo = repo_parts
        
        # Create issue title
        title = f"{alert_name} - {pod_name}"
        
        # Create issue body
        body = f"""## AI-Generated Incident Report

**Alert:** {alert_name}
**Pod:** {pod_name}
**Namespace:** {namespace}
**Timestamp:** {datetime.utcnow().isoformat()} UTC

### Analysis Results

**Root Cause:** {analysis.get('root_cause', 'Unknown')}
**Confidence:** {analysis.get('confidence', 0)}%
**Recommendation:** {analysis.get('recommendation', 'None')}
**Suggested Action:** {analysis.get('action', 'none')}

### Reasoning
{analysis.get('reasoning', 'No reasoning provided')}

### Next Steps
- Review the logs and metrics
- Implement the recommended action
- Monitor the deployment after recovery

---
*This issue was automatically created by the AI Self-Healing Platform*
"""
        
        # Create GitHub issue
        url = f"https://api.github.com/repos/{owner}/{repo}/issues"
        headers = {
            "Authorization": f"token {GITHUB_TOKEN}",
            "Accept": "application/vnd.github.v3+json"
        }
        data = {
            "title": title,
            "body": body,
            "labels": ["ai-generated", "incident", "self-healing"]
        }
        
        response = requests.post(url, headers=headers, json=data)
        
        if response.status_code == 201:
            issue_data = response.json()
            return {
                "status": "success",
                "issue_number": issue_data.get("number"),
                "issue_url": issue_data.get("html_url"),
                "message": f"GitHub issue #{issue_data.get('number')} created successfully"
            }
        else:
            return {
                "status": "error",
                "message": f"GitHub API error: {response.status_code} - {response.text}"
            }
    
    except Exception as e:
        return {
            "status": "error",
            "message": f"Exception creating GitHub issue: {str(e)}"
        }

def get_github_issue(issue_number):
    """Get details of a specific GitHub issue"""
    
    if not GITHUB_TOKEN or not GITHUB_REPO:
        return {"status": "error", "message": "GitHub credentials not configured"}
    
    try:
        repo_parts = GITHUB_REPO.split("/")
        if len(repo_parts) != 2:
            return {"status": "error", "message": "Invalid GITHUB_REPO format"}
        
        owner, repo = repo_parts
        
        url = f"https://api.github.com/repos/{owner}/{repo}/issues/{issue_number}"
        headers = {
            "Authorization": f"token {GITHUB_TOKEN}",
            "Accept": "application/vnd.github.v3+json"
        }
        
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            return response.json()
        else:
            return {
                "status": "error",
                "message": f"GitHub API error: {response.status_code}"
            }
    
    except Exception as e:
        return {
            "status": "error",
            "message": f"Exception getting GitHub issue: {str(e)}"
        }

def close_github_issue(issue_number):
    """Close a GitHub issue"""
    
    if not GITHUB_TOKEN or not GITHUB_REPO:
        return {"status": "error", "message": "GitHub credentials not configured"}
    
    try:
        repo_parts = GITHUB_REPO.split("/")
        if len(repo_parts) != 2:
            return {"status": "error", "message": "Invalid GITHUB_REPO format"}
        
        owner, repo = repo_parts
        
        url = f"https://api.github.com/repos/{owner}/{repo}/issues/{issue_number}"
        headers = {
            "Authorization": f"token {GITHUB_TOKEN}",
            "Accept": "application/vnd.github.v3+json"
        }
        data = {"state": "closed"}
        
        response = requests.patch(url, headers=headers, json=data)
        
        if response.status_code == 200:
            return {"status": "success", "message": f"Issue #{issue_number} closed successfully"}
        else:
            return {
                "status": "error",
                "message": f"GitHub API error: {response.status_code}"
            }
    
    except Exception as e:
        return {
            "status": "error",
            "message": f"Exception closing GitHub issue: {str(e)}"
        }
