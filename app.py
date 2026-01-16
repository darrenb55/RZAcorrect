from flask import Flask ,render_template , request , flash , redirect,url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

import mysql.connector

db = SQLAlchemy()
def create_app():
    app = Flask(__name__)
    app.secret_key = "os_db"
    app.config["SQLALCHEMY_DATABASE_URI"] = "mysql://tl_S2400491:tl_S2400491@ND-COMPSCI/tl_s2400491_rza"
    db.init_app(app)
    from route import register_routes
    register_routes(app,db)
    return app
