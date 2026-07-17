import os
from kubernetes import client, config
from dotenv import load_dotenv

load_dotenv()

def load_k8s_config():
    """Load Kubernetes configuration"""
    try:
        config.load_incluster_config()  # For running inside Kubernetes
    except:
        config.load_kube_config()  # For local development

def get_pod_status(pod_name, namespace="default"):
    """Get status of a specific pod"""
    load_k8s_config()
    
    v1 = client.CoreV1Api()
    try:
        pod = v1.read_namespaced_pod(pod_name, namespace)
        return {
            "name": pod.metadata.name,
            "status": pod.status.phase,
            "restarts": sum(container.restart_count for container in pod.status.container_statuses or []),
            "ready": all(container.ready for container in pod.status.container_statuses or [])
        }
    except Exception as e:
        return {"error": str(e)}

def restart_deployment(namespace, deployment_name):
    """Restart a Kubernetes deployment by rolling it"""
    load_k8s_config()
    
    apps_v1 = client.AppsV1Api()
    try:
        # Get current deployment
        deployment = apps_v1.read_namespaced_deployment(deployment_name, namespace)
        
        # Trigger rollout by updating annotation
        if deployment.spec.template.metadata is None:
            deployment.spec.template.metadata = client.V1ObjectMeta()
        
        if deployment.spec.template.metadata.annotations is None:
            deployment.spec.template.metadata.annotations = {}
        
        deployment.spec.template.metadata.annotations["kubectl.kubernetes.io/restartedAt"] = os.popen('date +%s').read().strip()
        
        # Update deployment
        apps_v1.patch_namespaced_deployment(
            deployment_name, 
            namespace, 
            deployment
        )
        
        return {"status": "success", "message": f"Deployment {deployment_name} restarted"}
    
    except Exception as e:
        return {"status": "error", "message": str(e)}

def scale_deployment(namespace, deployment_name, replicas):
    """Scale a deployment to a specific number of replicas"""
    load_k8s_config()
    
    apps_v1 = client.AppsV1Api()
    try:
        deployment = apps_v1.read_namespaced_deployment_scale(deployment_name, namespace)
        deployment.spec.replicas = replicas
        
        apps_v1.patch_namespaced_deployment_scale(
            deployment_name,
            namespace,
            deployment
        )
        
        return {"status": "success", "message": f"Scaled {deployment_name} to {replicas} replicas"}
    
    except Exception as e:
        return {"status": "error", "message": str(e)}

def get_deployment_status(namespace, deployment_name):
    """Get status of a deployment"""
    load_k8s_config()
    
    apps_v1 = client.AppsV1Api()
    try:
        deployment = apps_v1.read_namespaced_deployment(deployment_name, namespace)
        return {
            "name": deployment.metadata.name,
            "replicas": deployment.spec.replicas,
            "ready_replicas": deployment.status.ready_replicas,
            "available_replicas": deployment.status.available_replicas,
            "updated_replicas": deployment.status.updated_replicas
        }
    except Exception as e:
        return {"error": str(e)}

def delete_pod(namespace, pod_name):
    """Delete a pod (Kubernetes will recreate it based on deployment)"""
    load_k8s_config()
    
    v1 = client.CoreV1Api()
    try:
        v1.delete_namespaced_pod(pod_name, namespace)
        return {"status": "success", "message": f"Pod {pod_name} deleted successfully"}
    except Exception as e:
        return {"status": "error", "message": str(e)}
