from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/')
def dashboard():
    return """
    <html>
    <head><title>C2 Dashboard</title></head>
    <body>
        <h1>Red Team C2 Dashboard</h1>
        <div id="agents"></div>
        <script>
        function loadAgents() {
            fetch('/api/agents')
                .then(r => r.json())
                .then(agents => {
                    document.getElementById('agents').innerHTML = agents.map(agent => 
                        '<div style="border:1px solid #ccc; padding:10px; margin:5px;">' +
                        '<h3>' + agent.hostname + '</h3>' +
                        '<p>OS: ' + agent.os + '</p>' +
                        '<p>Last: ' + agent.last_seen + '</p>' +
                        '</div>'
                    ).join('');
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
    print("C2 Dashboard: http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=False)
