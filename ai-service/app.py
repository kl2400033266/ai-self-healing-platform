from flask import Flask, request, jsonify
from loki import query_logs
from prometheus import get_metrics
from llm import analyze_incident
from k8s_operations import restart_deployment, get_pod_status, scale_deployment, delete_pod
from github import create_github_issue
from slack import send_slack_notification
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

@app.route("/")
def index():
    return jsonify({
        "service": "ai-self-healing-service",
        "status": "running",
        "endpoints": {
            "health": "/health",
            "alert": "/alert (POST)",
            "analyze": "/analyze (POST)"
        }
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy", "service": "ai-self-healing-service"})

@app.route("/alert", methods=["POST"])
def handle_alert():
    """Receive Prometheus alerts and trigger AI analysis"""
    alert_data = request.json
    
    # Extract alert information
    alert_name = alert_data.get("alert", "unknown")
    namespace = alert_data.get("namespace", "default")
    pod_name = alert_data.get("pod", "unknown")
    
    # Query Loki for logs
    logs = query_logs(namespace, pod_name)
    
    # Get Prometheus metrics
    metrics = get_metrics(pod_name)
    
    # Analyze with LLM
    analysis = analyze_incident(alert_name, logs, metrics)
    
    # Create GitHub issue
    github_result = create_github_issue(analysis, alert_name, namespace, pod_name)
    
    # Send Slack notification
    slack_result = send_slack_notification(analysis, alert_name, namespace, pod_name, github_result)
    
    # Take action based on analysis and confidence
    action_taken = None
    confidence = analysis.get("confidence", 0)
    
    # Only perform auto-healing if confidence is high (> 80%)
    if confidence > 80:
        action = analysis.get("action")
        
        if action == "restart":
            result = restart_deployment(namespace, pod_name)
            action_taken = f"restart_deployment: {result.get('status', 'unknown')}"
            
        elif action == "scale":
            # Scale up to handle load
            result = scale_deployment(namespace, pod_name, 4)
            action_taken = f"scale_deployment: {result.get('status', 'unknown')}"
            
        elif action == "delete_pod":
            # Delete failed pod (Kubernetes will recreate it)
            result = delete_pod(namespace, pod_name)
            action_taken = f"delete_pod: {result.get('status', 'unknown')}"
            
        else:
            action_taken = "none (confidence too low for auto-healing)"
    else:
        action_taken = "none (confidence too low for auto-healing)"
    
    return jsonify({
        "alert": alert_name,
        "analysis": analysis,
        "action_taken": action_taken,
        "github_issue": github_result,
        "slack_notification": slack_result
    })

@app.route("/analyze", methods=["POST"])
def analyze():
    """Manual analysis endpoint for testing"""
    data = request.json
    alert_name = data.get("alert")
    logs = data.get("logs", "")
    metrics = data.get("metrics", {})
    
    analysis = analyze_incident(alert_name, logs, metrics)
    return jsonify(analysis)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
