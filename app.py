from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

COUNT = {'value': 100 + random.randint(0,20)}

@app.route('/')
def index():
    return render_template('index.html', title='Live User Count Tracker')

@app.get('/api/users/count')
def users_count():
    # Simulate increments
    COUNT['value'] += random.choice([0,1,1,2])
    return jsonify({'count': COUNT['value']})

if __name__ == '__main__':
    app.run(debug=True)
