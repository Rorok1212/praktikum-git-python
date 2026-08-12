from flask import Flask,jsonify,logging
app = flask(__name__)

@app.route('/')
def index():
    return "Hello, palembang!"

if __name__ == '__main__':
    app.run(debug=True)

@app.route('/tentang')
def tentang():
    return "ini project latihan git dengan flask."


@app.route('/api/status')
def status():
    return jsonify({"status": "OK", "kota": "Palembang"})

logging.basicConfig(level=logging.INFO)
@app.before_request
def log_request_info():
    logging.info("Ada request masuk")

@app.route("/ping")
def ping():
    return "pong"

