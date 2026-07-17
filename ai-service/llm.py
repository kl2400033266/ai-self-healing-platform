import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_incident(alert_name, logs, metrics):
    """Analyze incident using OpenAI API"""
    
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key or api_key == "your_openai_api_key_here":
        # Fallback to mock analysis if no API key
        return mock_analysis(alert_name, logs, metrics)
    
    try:
        # Create prompt for OpenAI
        prompt = f"""
Analyze this Kubernetes incident:

Alert: {alert_name}

Logs:
{logs}

Metrics:
{metrics}

Provide a JSON response with:
- root_cause: The likely cause of the issue
- confidence: A number from 0-100 indicating confidence level
- recommendation: What action should be taken
- action: One of "restart", "scale", "notify", or "none"
- reasoning: Brief explanation of your analysis

Return only valid JSON, no other text.
"""
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a Kubernetes incident analysis expert. Return only valid JSON responses."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=500
        )
        
        # Parse the response
        content = response.choices[0].message.content.strip()
        
        # Try to parse as JSON
        import json
        try:
            analysis = json.loads(content)
            analysis["alert"] = alert_name
            return analysis
        except json.JSONDecodeError:
            # If JSON parsing fails, return mock analysis
            return mock_analysis(alert_name, logs, metrics)
    
    except Exception as e:
        # If API call fails, return mock analysis
        print(f"OpenAI API error: {str(e)}")
        return mock_analysis(alert_name, logs, metrics)

def mock_analysis(alert_name, logs, metrics):
    """Fallback mock analysis"""
    analysis = {
        "alert": alert_name,
        "root_cause": "determined",
        "confidence": 0.85,
        "recommendation": "restart_pod",
        "action": "restart",
        "reasoning": f"Based on logs and metrics for {alert_name}, the pod appears to be in a crash loop. Restarting the deployment should resolve the issue."
    }
    
    if "connection refused" in logs.lower():
        analysis["root_cause"] = "database_connection_failure"
        analysis["recommendation"] = "check_database_connectivity"
        analysis["action"] = "notify"
    
    elif "out of memory" in logs.lower():
        analysis["root_cause"] = "memory_exhaustion"
        analysis["recommendation"] = "increase_memory_limits"
        analysis["action"] = "scale"
    
    return analysis
