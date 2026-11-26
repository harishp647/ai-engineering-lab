from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class EchoRequest(BaseModel):
    message: str


class Student(BaseModel):
    name: str
    age: int


@app.get("/health")
def health():
    return {
        "status": "online",
        "device": "Jetson Orin Nano"
    }


@app.post("/echo")
def echo(data: EchoRequest):
    return {
        "device": "Jetson Orin Nano",
        "received_message": data.message,
        "response": "Hello Alienware! Message received successfully."
    }


@app.post("/studentData")
def studentData(data: Student):
    return {
        "name": data.name,
        "age": data.age,
        "message": "Student data received successfully!"
    }