from flask import Flask
from APIRoutes import API

app =Flask(__name__)

app.register_blueprint(API)

if __name__ == '__main__':
    app.run(host='localhost',debug=True)