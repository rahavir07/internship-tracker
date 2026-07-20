from flask import Flask
from config import Config
from extensions import db, login_manager

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
login_manager.init_app(app)

login_manager.login_view = "main.login"


@login_manager.user_loader
def load_user(user_id):
    import models
    return models.User.query.get(int(user_id))


with app.app_context():

    import models
    from routes import main

    app.register_blueprint(main)

    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)