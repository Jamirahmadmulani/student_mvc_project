from flask import Flask
from config import Config
from models import db

from controllers import controller
from controllers import auth_controller


def create_app():

    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    with app.app_context():
        db.create_all()

   
    app.add_url_rule("/", "login", auth_controller.login, methods=["GET","POST"])

    
    app.add_url_rule("/register", "register", auth_controller.register, methods=["GET","POST"])

    
    app.add_url_rule("/logout", "logout", auth_controller.logout)

    
    app.add_url_rule("/home", "home", controller.home)

    
    app.add_url_rule("/students", "students", controller.index)

    
    app.add_url_rule("/add", "add_student", controller.add_student, methods=["GET","POST"])

    
    app.add_url_rule("/edit/<int:id>", "edit_student", controller.edit_student, methods=["GET","POST"])

    
    app.add_url_rule("/delete/<int:id>", "delete_student", controller.delete_student)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)