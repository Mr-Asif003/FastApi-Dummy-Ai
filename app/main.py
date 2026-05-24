from fastapi import FastAPI

app=FastAPI()

@app.get("/app")
def name():
    return {"message": "hello guys i am back"}