import os
import psycopg2
from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>SecOps Incident Dashboard</title>
    <style>
        body { font-family: 'Courier New', monospace; background-color: #0d1117; color: #c9d1d9; padding: 40px; }
        h1 { color: #58a6ff; border-bottom: 1px solid #30363d; padding-bottom: 10px; }
        .badge { background: #238636; color: white; padding: 4px 8px; border-radius: 4px; font-size: 12px; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        th, td { border: 1px solid #30363d; padding: 12px; text-align: left; }
        th { background-color: #161b22; color: #58a6ff; }
        .CRITICAL { color: #ff7b72; font-weight: bold; }
        .HIGH { color: #ffa657; font-weight: bold; }
        .MEDIUM { color: #d29922; }
    </style>
</head>
<body>
    <h1>🛡️ SecOps Vulnerability & Incident Tracker</h1>
    <p>Database Connection Status: <span class="badge">SECURELY CONNECTED VIA K8S SECRETS</span></p>
    <p>Connected Host: <strong>{{ db_host }}</strong> | Authenticated User: <strong>{{ db_user }}</strong></p>
    <table>
        <tr><th>CVE ID</th><th>Severity</th><th>Status</th><th>Description</th></tr>
        {% for row in incidents %}
        <tr>
            <td>{{ row[0] }}</td>
            <td class="{{ row[1] }}">{{ row[1] }}</td>
            <td>{{ row[2] }}</td>
            <td>{{ row[3] }}</td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
"""

def get_db_connection():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST"),
        port=os.environ.get("DB_PORT", "5432"),
        database=os.environ.get("DB_NAME"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD")
    )

@app.route("/")
def index():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT cve_id, severity, status, description FROM security_incidents ORDER BY id;")
        incidents = cur.fetchall()
        cur.close()
        conn.close()
        return render_template_string(
            HTML_TEMPLATE,
            incidents=incidents,
            db_host=os.environ.get("DB_HOST"),
            db_user=os.environ.get("DB_USER")
        )
    except Exception as e:
        return f"<h2>Database Connection Failed</h2><pre>{str(e)}</pre>", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)