#this file will define my database tables as python classes. each class is a table, each attribute a column, each object a row

#refresher for myself on foreign keys: column that must point to a row in another table. used to create relationships between tables

from sqlalchemy import ForeignKey, String

from sqlalchemy.orm import Mapped, mapped_column, relationship
from .database import Base 
#importing Base from database.py so that the table classes can inherit from it. This is necessary for creating the tables in the database.

class MuscleGroup(Base):
    __tablename__ = "muscle_groups" #name of the table in the database

    id: Mapped[int] = mapped_column(primary_key=True) #primary key column. unique identifier for each row in the table
    name: Mapped[str] = mapped_column(String(50), unique=True) #name of the muscle group. unique constraint to prevent duplicates. so there can only ever be one "chest", "legs", etc.
    exercises: Mapped[list["Exercises"]] = relationship(back_populates="muscle_group") #relationship to the Exercises table. back_populates is used to create a bidirectional relationship between the two tables. so that when you query a muscle group, you can also get all the exercises that belong to it.

class Exercises(Base):
    __tablename__ = "exercises" #name of the table in the database

    id: Mapped[int] = mapped_column(primary_key=True) #primary key column. unique identifier for each row in the table
    name: Mapped[str] = mapped_column(String(100)) #name of the exercise
    muscle_group_id: Mapped[int] = mapped_column(ForeignKey("muscle_groups.id")) #foreign key column. must point to a row in the muscle_groups table. used to create a relationship between the two tables.
    muscle_group: Mapped["MuscleGroup"] = relationship(back_populates="exercises") #relationship to the MuscleGroup table. back_populates is used to create a bidirectional relationship between the two tables. so that when you query an exercise, you can also get the muscle group that it belongs to.

    #the other three tables (workouts, workout_exercises, and scheduled_workouts) will be added later. keeping the project small for now. will add more features later.