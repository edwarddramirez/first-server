import os

from flask import Flask

def create_app(test_config = None):
    # create and configure the app
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY = 'dev',
        DATABASE = os.path.join(app.instance_path, 'flaskr.sqlite'),
    )

    if test_config is None:
        # load the instance config, if it exists, when not testing
        app.config.from_pyfile('config.py', silent = True)
    else:
        # load test config if passed in
        app.config.from_mapping(test_config)

    # ensure the instance folder exists
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # initialize db
    import db # NOTE(ed): may need to make this local import
    db.init_app(app)

    # a simple page that sayas hello
    @app.route('/hello')
    def hello():
        return "Hello, World!"
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug = True)

    # initialize db from python -- identical to db.init_db_command
    # with app.app_context():
    #     from db import init_db
    #     init_db()
    #     print("Initialized the database with Python")