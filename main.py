from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import csv

# 1. Create the FastAPI app (the "waiter")
app = FastAPI()

# 2. Add the CORS "VIP List" to allow requests from anywhere
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],     # The "*" means "allow any website"
    allow_credentials=True,
    allow_methods=["GET"],   # We only need to allow GET (reading data)
    allow_headers=["*"],
)

# 3. Read the CSV data into memory
students_data = []

# Make sure 'q-fastapi.csv' is in the same folder as this Python file!
with open('q-fastapi.csv', mode='r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        # We convert studentId to an integer, as requested
        students_data.append({
            "studentId": int(row["studentId"]),
            "class": row["class"]
        })

# 4. Create the endpoint that listens at /api
@app.get("/api")
def get_students(class_param: Optional[List[str]] = Query(None, alias="class")):
    
    # If the user didn't specify any classes (just went to /api), return everyone
    if class_param is None:
        return {"students": students_data}
    
    # If they DID specify classes, we need to filter our list.
    # By looping through our original 'students_data', we automatically
    # preserve the exact same order as the CSV file!
    filtered_students = []
    for student in students_data:
        if student["class"] in class_param:
            filtered_students.append(student)
            
    return {"students": filtered_students}