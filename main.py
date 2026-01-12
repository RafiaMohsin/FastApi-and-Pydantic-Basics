from fastapi import FastAPI,Path, HTTPException, Query
from pydantic import BaseModel,Field,computed_field
from fastapi.responses import JSONResponse
#to handle description and examples in path and query parameters
from typing import Annotated,Literal,Optional
import json

app = FastAPI()
class Patient(BaseModel):
    id: Annotated[str,Field(...,description="Unique identifier for the patient", examples=["P001"])]
    name: Annotated[str,Field(...,description="Full name of the patient", examples=["Ali Khan"])]
    city: Annotated[str,Field(...,description="City where the patient resides", examples=["Lahore"])]
    age: Annotated[int,Field(...,gt=0,lt=120,description="Age of the patient in years", examples=[25, 40])]
    gender: Annotated[Literal['Male','Female'],Field(...,description="Gender of the patient", examples=["Male"])]
    height_cm: Annotated[float,Field(...,gt=0,description="Height of the patient in centimeters", examples=[170.5])] 
    weight_cm: Annotated[float,Field(...,gt=0,description="Weight of the patient in kilograms", examples=[70.2])]
    
    @computed_field
    @property   
    def bmi(self) -> float:
        height_m = self.height_cm / 100  # convert cm to meters 
        bmi_value = self.weight_cm / (height_m ** 2)
        return round(bmi_value, 2)
    
    @computed_field
    @property
    def verdict(self) -> str:
        bmi = self.bmi
        if bmi < 18.5:
            return "Underweight"
        elif 18.5 <= bmi < 24.9:
            return "Normal weight"
        elif 25 <= bmi < 29.9:
            return "Overweight"
        else:
            return "Obese"

class PatientUpdate(BaseModel):
    
    name: Annotated[Optional[str],Field(default=None)]
    city: Annotated[Optional[str],Field(default=None)]
    age: Annotated[Optional[int],Field(default=None,gt=0)]
    gender: Annotated[Optional[Literal['Male','Female']],Field(default=None)]
    height_cm: Annotated[Optional[float],Field(default=None,gt=0)] 
    weight_cm: Annotated[Optional[float],Field(default=None,gt=0)]
    


def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)
    return data
def save_data(data):
    with open('patients.json','w') as f:
        json.dump(data,f)
@app.get("/")
async def read_root():

    return {"message": "Hello, World!"}

@app.get('/about')
def about():
    return {"message":"Rafia is bestt."}

@app.get('/view')
def view_data():
    data = load_data()
    return data

@app.get('/view/{patient_id}')
def view_patient(patient_id: str = Path(..., description ="The ID of the patient to retrieve", examples="P001")):
    data = load_data()
    if  patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail="Patient not found")

@app.get('/sort')
def sort_data(sort_by: str = Query(..., description="Sort the patient data on the basis of height, bmi, weight" ),order: str = Query("asc", description="Order of sorting: asc or desc")):
    valid_fields = {"height_cm", "bmi", "weight_cm"}
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort_by field. Must be one of {valid_fields}")
    if order not in {"asc", "desc"}:
        raise HTTPException(status_code=400, detail="Invalid order. Must be 'asc' or 'desc'")
    data = load_data()
    sort_order = True if order == "desc" else False
    sorted_data = sorted(data.values(), key = lambda x: x.get(sort_by), reverse=sort_order)
    return sorted_data

@app.post('/create')
def create_patient(patient: Patient):
    #load existing data
    data = load_data()
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient with this ID already exists")
    #add new patient
    data[patient.id] = patient.model_dump(exclude=['id'])
    #save back to file
    save_data(data)
    return JSONResponse(status_code=201, content={"message": "Patient created successfully", "patient_id": patient.id})

@app.put('/edit/{patient_id}')
def edit_patient(patient_id: str, patient_update: PatientUpdate):
    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")
    existing_patient = data[patient_id]
    update_data = patient_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        existing_patient[key] = value
    existing_patient['id'] = patient_id

    patient_obj = Patient(**existing_patient)
    existing_patient = patient_obj.model_dump(exclude=['id'])
    data[patient_id] = existing_patient
    save_data(data)
    return JSONResponse(status_code=201, content={"message": "Patient updated successfully", "patient_id": patient_id})

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):
    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")
    del data[patient_id]
    save_data(data)
    return JSONResponse(status_code=200, content={"message": "Patient deleted successfully", "patient_id": patient_id})