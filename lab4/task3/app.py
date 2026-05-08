from flask import Flask, render_template, jsonify, request, make_response


app = Flask(__name__)


@app.route('/set_cookie')
def set_cookie():
    resp = make_response(jsonify({'message': 'Username cookie set'}))
    resp.set_cookie('username', 'gato')
    return resp, 200


@app.route('/get_cookie')
def get_cookie():
    username = request.cookies.get('username')
    if not username:
        return jsonify({'error': 'No username cookie found'}), 404
    return jsonify({'username': username}), 200


@app.route('/delete_cookie')
def delete_cookie():
    resp = make_response(jsonify({'message': 'Username cookie deleted'}))
    resp.delete_cookie('username')
    return resp, 200




def main():
    app.run(debug=True)

if __name__ == "__main__":
    main()