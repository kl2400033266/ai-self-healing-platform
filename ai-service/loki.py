import os
import requests
from dotenv import load_dotenv

load_dotenv()

LOKI_URL = os.getenv("LOKI_URL", "http://loki:3100")

def query_logs(namespace, pod_name, time_range="1h"):
    """Query Loki for logs from a specific pod"""
    
    query = f'{{namespace="{namespace}", pod="{pod_name}"}}'
    
    try:
        response = requests.get(
            f"{LOKI_URL}/loki/api/v1/query_range",
            params={
                "query": query,
                "start": f"now-{time_range}",
                "end": "now",
                "limit": 1000
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            logs = []
            for result in data.get("data", {}).get("result", []):
                for value in result.get("values", []):
                    logs.append(value[1])
            return "\n".join(logs)
        else:
            return f"Error querying Loki: {response.status_code}"
    
    except Exception as e:
        return f"Exception querying Loki: {str(e)}"

def query_logs_by_label(label_selector, time_range="1h"):
    """Query logs by custom label selector"""
    
    try:
        response = requests.get(
            f"{LOKI_URL}/loki/api/v1/query_range",
            params={
                "query": label_selector,
                "start": f"now-{time_range}",
                "end": "now",
                "limit": 1000
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            logs = []
            for result in data.get("data", {}).get("result", []):
                for value in result.get("values", []):
                    logs.append(value[1])
            return "\n".join(logs)
        else:
            return f"Error querying Loki: {response.status_code}"
    
    except Exception as e:
        return f"Exception querying Loki: {str(e)}"
