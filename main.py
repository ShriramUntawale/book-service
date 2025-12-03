
from fastapi import FastAPI


from routers.book_router import book
app = FastAPI()
app.include_router(book)


@app.get("/")
def read_root():
    return {"Hello": "World"}


def main():
    print("Hello from book-service!")


if __name__ == "__main__":
    main()
