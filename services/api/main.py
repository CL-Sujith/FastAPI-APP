"""
Main file to run fastapi Application
"""
from fastapi import FastAPI #pylint: disable=import-error


app = FastAPI()



@app.get('/')
def welcome():
    """
    Home
    """
    return {
        "message": "Welcome to FastAPI Project"
    }
