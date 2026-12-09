from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/encrypter')
def encryption_page():
    return render_template('encrypt.html', hide_or_show='hide')

@app.route('/decrypter')
def decryption_page():
    return render_template('decrypt.html', hide_or_show='hide')

if __name__ == '__main__':
    app.run(debug=True)