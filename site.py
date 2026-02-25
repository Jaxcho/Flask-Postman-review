from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        user_input = request.form.get('user_input', '')
        return render_template('index.html', submitted=user_input)
    return render_template('index.html', submitted=None)


@app.route('/api/data', methods=['GET', 'POST'])
def api_data():
    if request.method == 'POST':
        data = request.get_json(silent=True)
        return jsonify({'message': 'Data received', 'data': data}), 200
    return jsonify({'message': 'Hello from API'}), 200


if __name__ == '__main__':
    app.run(debug=True)