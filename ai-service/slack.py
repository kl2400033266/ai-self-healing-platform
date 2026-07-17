import os
import requests
from dotenv import load_dotenv

load_dotenv()

SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")

def send_slack_notification(analysis, alert_name, namespace, pod_name, github_issue=None):
    """Send Slack notification for detected incident"""
    
    if not SLACK_WEBHOOK_URL or SLACK_WEBHOOK_URL == "your_slack_webhook_url_here":
        return {"status": "skipped", "message": "Slack webhook not configured"}
    
    try:
        # Create Slack message
        message = {
            "text": f"🚨 AI Incident Detected",
            "blocks": [
                {
                    "type": "header",
                    "text": {
                        "type": "plain_text",
                        "text": "🚨 AI Incident Detected"
                    }
                },
                {
                    "type": "section",
                    "fields": [
                        {
                            "type": "mrkdwn",
                            "text": f"*Service:*\n{pod_name}"
                        },
                        {
                            "type": "mrkdwn",
                            "text": f"*Alert:*\n{alert_name}"
                        },
                        {
                            "type": "mrkdwn",
                            "text": f"*Namespace:*\n{namespace}"
                        },
                        {
                            "type": "mrkdwn",
                            "text": f"*Confidence:*\n{analysis.get('confidence', 0)}%"
                        }
                    ]
                },
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": f"*Root Cause:*\n{analysis.get('root_cause', 'Unknown')}"
                    }
                },
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": f"*Recommendation:*\n{analysis.get('recommendation', 'None')}"
                    }
                },
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": f"*Suggested Action:*\n{analysis.get('action', 'none')}"
                    }
                }
            ]
        }
        
        # Add GitHub issue link if available
        if github_issue and github_issue.get("status") == "success":
            issue_number = github_issue.get("issue_number")
            issue_url = github_issue.get("issue_url")
            message["blocks"].append({
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*GitHub Issue:*\n<#{issue_url}|#{issue_number}>"
                }
            })
        
        # Add reasoning
        if analysis.get("reasoning"):
            message["blocks"].append({
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*AI Reasoning:*\n_{analysis.get('reasoning')}_"
                }
            })
        
        # Send to Slack
        response = requests.post(SLACK_WEBHOOK_URL, json=message)
        
        if response.status_code == 200:
            return {"status": "success", "message": "Slack notification sent successfully"}
        else:
            return {
                "status": "error",
                "message": f"Slack API error: {response.status_code} - {response.text}"
            }
    
    except Exception as e:
        return {
            "status": "error",
            "message": f"Exception sending Slack notification: {str(e)}"
        }

def send_simple_slack_message(text):
    """Send a simple text message to Slack"""
    
    if not SLACK_WEBHOOK_URL or SLACK_WEBHOOK_URL == "your_slack_webhook_url_here":
        return {"status": "skipped", "message": "Slack webhook not configured"}
    
    try:
        message = {"text": text}
        response = requests.post(SLACK_WEBHOOK_URL, json=message)
        
        if response.status_code == 200:
            return {"status": "success", "message": "Message sent successfully"}
        else:
            return {
                "status": "error",
                "message": f"Slack API error: {response.status_code}"
            }
    
    except Exception as e:
        return {
            "status": "error",
            "message": f"Exception: {str(e)}"
        }
