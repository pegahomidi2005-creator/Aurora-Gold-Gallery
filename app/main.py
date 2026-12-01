from fastapi import FastAPI

app = FastAPI(title="Gold Gallery Management System")


@app.get("/")
def home():
    return {"message": "Gold Gallery Management System"}


@app.get("/health")
def health():
    return {"status": "OK"}


@app.get("/customers")
def customers():
    return {"message": "Customer list"}


@app.get("/products")
def products():
    return {"message": "Gold product list"}


@app.get("/sales")
def sales():
    return {"message": "Sales list"}
