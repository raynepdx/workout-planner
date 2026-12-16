#entry point. creates tables if they dont exist, creates fastapi app, and defines one test endpoint

from fastapi import FastAPI
from .database import engine, Base

#IMPORTANT: this line registers MuscleGroup and Exercises with the Base class. This is necessary for creating the tables in the database. No line, no create_all
from . import models

Base.metadata.create_all(bind=engine) #creates tables in the database if they dont exist. wont alter existing tables. reset docker after editing model. look into alembic?

app = FastAPI(title="Workout Planner API")

#decarator. registers function as handler for GET requests to root address of API
@app.get("/")
def read_root():
    return {"message": "Workout Planner API is running"}