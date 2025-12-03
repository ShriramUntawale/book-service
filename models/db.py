from sqlmodel import create_engine, SQLModel, Session


engine = create_engine("sqlite:///database.db")
SQLModel.metadata.create_all(engine)


def get_db():
    with Session(engine) as session:
        yield session
