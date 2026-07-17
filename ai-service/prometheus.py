import os
import requests
from dotenv import load_dotenv

load_dotenv()

PROMETHEUS_URL = os.getenv("PROMETHEUS_URL", "http://prometheus-kube-prometheus-prometheus:9090")

def get_metrics(pod_name, namespace="default"):
    """Get Prometheus metrics for a specific pod"""
    
    metrics = {}
    
    # Query pod restart count
    metrics["restarts"] = query_prometheus(
        f'kube_pod_container_status_restarts_total{{pod="{pod_name}",namespace="{namespace}"}}'
    )
    
    # Query CPU usage
    metrics["cpu_usage"] = query_prometheus(
        f'rate(container_cpu_usage_seconds_total{{pod="{pod_name}",namespace="{namespace}"}}[5m])'
    )
    
    # Query memory usage
    metrics["memory_usage"] = query_prometheus(
        f'container_memory_usage_bytes{{pod="{pod_name}",namespace="{namespace}"}}'
    )
    
    return metrics

def query_prometheus(query):
    """Execute a Prometheus query"""
    
    try:
        response = requests.get(
            f"{PROMETHEUS_URL}/api/v1/query",
            params={"query": query}
        )
        
        if response.status_code == 200:
            data = response.json()
            results = data.get("data", {}).get("result", [])
            if results:
                return results[0].get("value", [0, "0"])[1]
            return "0"
        else:
            return f"Error: {response.status_code}"
    
    except Exception as e:
        return f"Exception: {str(e)}"

def get_alerts():
    """Get current Prometheus alerts"""
    
    try:
        response = requests.get(f"{PROMETHEUS_URL}/api/v1/alerts")
        
        if response.status_code == 200:
            data = response.json()
            return data.get("data", {}).get("alerts", [])
        else:
            return []
    
    except Exception as e:
        return []
