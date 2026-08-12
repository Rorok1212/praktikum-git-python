from flask import Flask
app = flask(__name__)

@app.route('/')
def index():
    return "Hello, plg"

if __name__ == '__main__':
    app.run(debug=True)

import logging
logging.basicConfig(level=logging.INFO)
@app.before_request
def log_request_info():
    logging.info("Ada request masuk")

@app.route("/ping")
def ping():
    return "pong"
