from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>🚀 Hello from Kubernetes on AWS!</h1><p>Deployed with EKS + Prometheus + Grafana</p>"

@app.route('/health')
def health():
    return {"status": "healthy"}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
