# AI-Powered Self-Healing Platform for Kubernetes

An intelligent, automated incident management system that combines Kubernetes, observability tools, and AI to detect, analyze, and recover from application failures automatically.

## 🎯 Overview

This platform demonstrates modern cloud-native operations by integrating:
- **Kubernetes** for container orchestration
- **Prometheus & Grafana** for metrics monitoring
- **Loki** for centralized logging
- **OpenAI GPT-4o-mini** for AI-powered incident analysis
- **GitHub API** for automated issue tracking
- **Slack Webhooks** for real-time notifications
- **Kubernetes Python Client** for automated recovery actions

## ✨ Features

- **Real-time Monitoring**: Prometheus metrics collection with Grafana dashboards
- **Centralized Logging**: Loki aggregates logs from all Kubernetes pods
- **AI-Powered Analysis**: OpenAI analyzes incidents to determine root cause and confidence
- **Automated Issue Tracking**: GitHub issues created automatically for each incident
- **Real-time Notifications**: Slack alerts sent when incidents are detected
- **Self-Healing**: Kubernetes automated recovery based on AI confidence scores
- **Confidence-Based Decisions**: Only performs automated actions when AI confidence > 80%

## 🏗️ System Architecture

```
                 User/Application
                         │
                         ▼
                Kubernetes Cluster
                         │
        ┌────────────────┼────────────────┐
        │                │                │
   Prometheus        Grafana          Loki
    (Metrics)                        (Logs)
        │                               │
        └───────────────┬───────────────┘
                        │
                 AI Service (Flask)
                        │
        ┌───────────────┼────────────────────┐
        │               │                    │
   OpenAI API      GitHub API          Slack Webhook
        │
        ▼
 Kubernetes Python Client
        │
        ▼
 Restart / Scale / Recover
```

## 🛠️ Technology Stack

- **Backend**: Python 3.14, Flask
- **Containerization**: Docker, Docker Desktop
- **Orchestration**: Kubernetes (Docker Desktop)
- **Package Management**: Helm
- **Monitoring**: Prometheus, Grafana
- **Logging**: Loki, Promtail
- **AI/ML**: OpenAI GPT-4o-mini
- **Automation**: GitHub API, Slack Webhooks
- **Kubernetes Client**: Python Kubernetes Client

## 📁 Project Structure

```
ai-self-healing-platform/
│
├── backend/                    # Flask application
│   ├── app.py                 # Main Flask app
│   ├── requirements.txt       # Python dependencies
│   ├── Dockerfile             # Docker image definition
│   ├── .dockerignore          # Docker ignore file
│   ├── deployment.yaml        # Kubernetes deployment
│   └── service.yaml           # Kubernetes service
│
├── ai-service/                # AI analysis service
│   ├── app.py                 # Flask API endpoints
│   ├── llm.py                 # OpenAI integration
│   ├── loki.py                # Loki log queries
│   ├── prometheus.py          # Prometheus metrics
│   ├── k8s_operations.py     # Kubernetes operations
│   ├── github.py             # GitHub API integration
│   ├── slack.py               # Slack notifications
│   ├── requirements.txt       # Python dependencies
│   └── .env                   # Environment variables
│
├── screenshots/               # Project screenshots
├── docs/                      # Additional documentation
├── README.md                  # This file
├── .gitignore                 # Git ignore file
└── LICENSE                    # License file
```

## 🚀 Installation

### Prerequisites

- Python 3.14+
- Docker Desktop
- Kubernetes (Docker Desktop Kubernetes)
- Helm
- OpenAI API Key
- GitHub Personal Access Token
- Slack Webhook URL (optional)

### Step 1: Clone the Repository

```bash
git clone https://github.com/kl2400033266/ai-self-healing-platform.git
cd ai-self-healing-platform
```

### Step 2: Backend Setup

```bash
cd backend
pip install -r requirements.txt
python app.py
```

### Step 3: Docker Setup

```bash
docker build -t ai-self-healing-platform:latest .
docker run -p 5000:5000 ai-self-healing-platform:latest
```

### Step 4: Kubernetes Deployment

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
```

### Step 5: Install Monitoring Stack

```bash
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update
helm install prometheus prometheus-community/kube-prometheus-stack
```

### Step 6: Install Logging Stack

```bash
helm repo add grafana https://grafana.github.io/helm-charts
helm repo update
helm install loki grafana/loki-stack
```

### Step 7: AI Service Setup

```bash
cd ai-service
pip install -r requirements.txt
# Configure .env file with your API keys
python app.py
```

## 🎮 Running the Project

### Start Backend Application

```bash
cd backend
python app.py
```

Access at: http://localhost:5000

### Start AI Service

```bash
cd ai-service
python app.py
```

Access at: http://localhost:5001

### Access Grafana

```bash
kubectl port-forward svc/prometheus-grafana 3000:80
```

Access at: http://localhost:3000
- Username: `admin`
- Password: (retrieved from Kubernetes secret)

### Access Prometheus

```bash
kubectl port-forward svc/prometheus-kube-prometheus-prometheus 9090:9090
```

Access at: http://localhost:9090

## 🔌 API Endpoints

### Backend API (Port 5000)

- `GET /` - Home page
- `GET /health` - Health check

### AI Service API (Port 5001)

- `GET /` - Service info and available endpoints
- `GET /health` - Health check
- `POST /alert` - Receive Prometheus alerts and trigger AI analysis
- `POST /analyze` - Manual analysis endpoint for testing

### Example: Analyze Endpoint

```bash
curl -X POST http://localhost:5001/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "alert": "DatabaseFailure",
    "logs": "Database connection refused",
    "metrics": {"cpu": "95%", "memory": "900MB"}
  }'
```

## 🤖 AI Workflow

1. **Incident Detection**: Prometheus detects an anomaly
2. **Log Collection**: Loki captures relevant logs
3. **AI Analysis**: OpenAI analyzes logs and metrics
4. **Root Cause**: AI determines the likely cause with confidence score
5. **Decision Making**: If confidence > 80%, proceed with automated action
6. **Issue Creation**: GitHub issue automatically created
7. **Notification**: Slack alert sent to team
8. **Auto-Healing**: Kubernetes performs recovery action (restart/scale/delete)

## 📸 Screenshots

*(Add screenshots here after testing)*

### Flask Application
- [ ] Home page screenshot
- [ ] Health endpoint screenshot

### Docker
- [ ] Docker containers running

### Kubernetes
- [ ] Pods running
- [ ] Services deployed

### Grafana
- [ ] Dashboard overview
- [ ] CPU metrics
- [ ] Memory metrics
- [ ] Pod metrics

### Loki
- [ ] Log aggregation interface
- [ ] Application logs

### AI Service
- [ ] Analyze endpoint response
- [ ] AI analysis result

### GitHub Integration
- [ ] Automatically created issue
- [ ] Issue details with AI analysis

### Slack Notifications
- [ ] Incident alert in Slack
- [ ] GitHub issue link

### Auto-Healing
- [ ] Pod deletion and recreation
- [ ] Automated recovery action

## 🔮 Future Improvements

- [ ] Support for multiple LLM providers (Ollama, Hugging Face)
- [ ] Advanced rollback strategies
- [ ] Multi-cluster support
- [ ] Custom alert rules configuration
- [ ] Web UI for manual intervention
- [ ] Historical incident analysis
- [ ] Integration with additional notification channels
- [ ] Support for custom Kubernetes resources
- [ ] Performance optimization for large-scale deployments

## 📝 Environment Variables

Create a `.env` file in `ai-service/`:

```env
# OpenAI API Key
OPENAI_API_KEY=your_openai_api_key_here

# Loki URL
LOKI_URL=http://loki:3100

# Prometheus URL
PROMETHEUS_URL=http://prometheus-kube-prometheus-prometheus:9090

# GitHub Configuration
GITHUB_TOKEN=your_github_token_here
GITHUB_REPO=username/repository-name

# Slack Configuration
SLACK_WEBHOOK_URL=your_slack_webhook_url_here
```

## 🧪 Testing

### Test Flask Application

```bash
cd backend
python app.py
curl http://localhost:5000/health
```

### Test AI Service

```bash
cd ai-service
python app.py
curl http://localhost:5001/health
```

### Test Kubernetes Deployment

```bash
kubectl get pods
kubectl get services
kubectl get deployment
```

### Test AI Analysis

```bash
curl -X POST http://localhost:5001/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "alert": "TestAlert",
    "logs": "Connection refused to database",
    "metrics": {"cpu": "80%", "memory": "512MB"}
  }'
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**K L** - [GitHub](https://github.com/kl2400033266)

## 🙏 Acknowledgments

- OpenAI for GPT-4o-mini API
- Prometheus and Grafana communities
- Kubernetes and Helm communities
- Cloud Native Computing Foundation

---

**Note**: This is a portfolio project demonstrating cloud-native infrastructure, observability, AI integration, and automated operations. Always test thoroughly before using in production environments.
