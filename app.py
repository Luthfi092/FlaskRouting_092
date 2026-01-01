from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

   
        if username == 'admin' and password == 'admin':
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error="Username atau Password salah")

    return render_template('login.html')


@app.route('/dashboard')
def dashboard():
    return "<h2>Login Berhasil</h2><p>Selamat datang di Dashboard</p>"

if __name__ == '__main__':
    app.run(debug=True)
