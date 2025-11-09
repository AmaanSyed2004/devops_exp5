from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route('/submit', methods=['POST'])
def submit():
    # Accept JSON or form-encoded
    data = request.get_json(silent=True)
    if data is None:
        data = request.form.to_dict()

    name = data.get('name')
    email = data.get('email')

    if not name or not email:
        return jsonify({'success': False, 'error': 'name and email are required', 'data': data}), 400

    # Example processing: echo back and include a simple greeting
    resp = {
        'success': True,
        'message': f'Thanks {name}! We received your submission.',
        'data': data
    }
    return jsonify(resp), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
