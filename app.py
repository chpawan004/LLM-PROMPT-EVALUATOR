from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# Initialize database
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS evaluations
                 (prompt TEXT, response TEXT, accuracy INT, relevance INT, coherence INT)''')
    conn.commit()
    conn.close()

init_db()

# Dummy response (can replace with real LLM later)
def generate_response(prompt):
    return f"Generated response for: {prompt}"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    prompt = request.form['prompt']
    response = generate_response(prompt)
    return jsonify({'response': response})

@app.route('/submit', methods=['POST'])
def submit():
    data = request.json
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("INSERT INTO evaluations VALUES (?, ?, ?, ?, ?)",
              (data['prompt'], data['response'],
               data['accuracy'], data['relevance'], data['coherence']))
    conn.commit()
    conn.close()
    return jsonify({'status': 'saved'})

if __name__ == "__main__":
    app.run(debug=True)
