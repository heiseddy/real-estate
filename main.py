from src import create_app, db


if __name__ == "__main__":
    app = create_app()
    app.run()
    db.create_all()



