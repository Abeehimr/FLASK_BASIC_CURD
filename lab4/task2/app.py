from flask import Flask, render_template, jsonify, request, session, url_for, redirect

app = Flask(__name__)
app.secret_key = "gato"

@app.route('/')
def index():
    if 'username' in session:
        # user is logged in, show welcome message and logout option
        return render_template('index.html', username=session['username'],logged_in=True)
    else:
        # not logged in, redirect to login page
        return redirect(url_for('login',methods=['GET']))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        session['username'] = request.form['username']
        return redirect(url_for('index'))
    else:
        return render_template('login.html', logged_in=False)

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('index'))


def main():
    app.run(debug=True)

if __name__ == "__main__":
    main()