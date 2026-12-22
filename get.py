from fastapi import FastAPI

# 1. Instantiate the FastAPI app (The Waiter)
app = FastAPI()

# 2. The @app.get decorator binds the function to the URL "/"
@app.get("/")
def home():
    # 3. FastAPI converts this dictionary to JSON automatically
    return {"message": "Welcome"}