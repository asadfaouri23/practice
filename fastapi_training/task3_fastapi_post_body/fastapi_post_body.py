from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
app = FastAPI()

# Body model
class User(BaseModel):
    name: str

@app.post("/hello")
def say_hello(user: User):
    return {"message": "Hello " + user.name}
# Run main
if __name__ == "__main__":
     uvicorn.run(app, host="127.0.0.1", port=8000)