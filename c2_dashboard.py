#!/usr/bin/env python3
"""
Web Dashboard for C2 Management
FOR AUTHORIZED TESTING ONLY
"""

from flask import Flask, render_template, jsonify, request
import sqlite3
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def dashboard():
    """Main dashboard page"""
    return """
    <html>
    <head>
        <title>Red Team C2 Dashboard</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .agent { border: 1px solid #ccc; padding: 15px; margin: 10px 0; }
            .online { background-color: #d4edda; }
            .offline { background-color: #f8d7da; }
        </style>
    </head>
    <body>
        <h1>Ì¥¥ Red Team C2 Dashboard</h1>
        <div id="agents"></div>
        
        <script>
        function loadAgents() {
            fetch('/api/agents')
                .then(r => r.json())
                .then(agents => {
                    document.getElementById('agents').innerHTML = agents.map(agent => `
                        <div class="agent ${agent.status === 'Active' ? 'online' : 'offline'}">
                            <h3>${agent.hostname} (${agent.id})</h3>
                            <p>OS: ${agent.os} | Last Seen: ${agent.last_seen}</p>
                            <p>Privileges: ${agent.privileges ? 'Admin' : 'User'}</p>
                        </div>
                    `).join('');
                });
        }
        
        setInterval(loadAgents, 5000);
        loadAgents();
        </script>
    </body>
    </html>
    """

@app.route('/api/agents')
def get_agents():
    """API endpoint for agent data"""
    conn = sqlite3.connect('c2_database.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM agents ORDER BY last_seen DESC')
    agents = cursor.fetchall()
    
    result = []
    for agent in agents:
        result.append({
            'id': agent[0],
            'hostname': agent[1],
            'os': agent[2],
            'first_seen': agent[3],
            'last_seen': agent[4],
            'privileges': bool(agent[5]),
            'status': agent[6]
        })
    
    conn.close()
    return jsonify(result)

if __name__ == '__main__':
    print("Ìºê Starting C2 Web Dashboard on http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=False)
