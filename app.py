from flask import Flask
app = flask(__name__)

@app.route('/')
def index():
    return "Hello, palembang!"

if __name__ == '__main__':
    app.run(debug=True)

@app.route('/tentang')
def tentang():
    return "ini project latihan git dengan flask."

from flask import jsonify

@app.route('/api/status')
def status():
    return jsonify({"status": "OK", "kota": "Palembang"})