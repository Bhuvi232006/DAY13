from fastapi import FastAPI              # get FastAPI

app = FastAPI()                          # create your app

@app.get("/greet")                       # when someone asks to GET /greet
def greet(name: str = "World"):          # take a name; if none, use "World"
    return {"message": "Hello " + name}  # send the answer back