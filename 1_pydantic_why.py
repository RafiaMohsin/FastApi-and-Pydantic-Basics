from pydantic import BaseModel, EmailStr, AnyUrl,Field
from typing import List,Dict,Optional,Annotated
class Patient(BaseModel):
    name: Annotated[str,Field(min_length=2, max_length=50,title="Full Name of the patient",description="Enter the full name of the patient between 2 to 50 characters",examples=["John Doe","Jane Smith"])]
    age: int = Field(gt=0,lt=120)
    linkedin_url: AnyUrl
    email: EmailStr
    weight: Annotated[float,Field(gt=0,strict=True,description="Weight of the patient in kilograms")]
    #height_cm: float
    married: Annotated[bool,Field(default=False,description="Marital status of the patient" )]
    allergies: Annotated[Optional[List[str]] , Field(max_length=5, default=None)]
    contact_details: dict[str,str]
    

def insert_patient(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("Inserting patient into the database...")
def update_patient(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.email)
    print("Updating patient into the database...")
patient_info = {'name': 'John Doe', 'age': '40','linkedin_url': 'http://linkedin.com/13332','email': "abc@gmail.com",'weight': 80.5, 'contact_details': {'phone': '123-456-7890', 'address': '123 Main St'}}

patient1 = Patient(**patient_info)
update_patient(patient1)