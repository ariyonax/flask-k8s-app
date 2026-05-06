from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <body style='font-family:Arial; text-align:center; margin-top:100px;'>
        <h1 style='color:green;'>Flask App Running on Kubernetes!</h1>
        <p>Deployed via Jenkins CI/CD Pipeline</p>
    </body>
    </html>
    """

@app.route('/health')
def health():
    return {"status": "healthy"}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
