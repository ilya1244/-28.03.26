from flask import Flask

app = Flask(__name__, template_folder='templates')

from routes.cats import cats_bp
app.register_blueprint(cats_bp)

from routes.dogs import dogs_bp
app.register_blueprint(dogs_bp)

if __name__ == '__main__':
    app.run(port=7200, debug=True)


