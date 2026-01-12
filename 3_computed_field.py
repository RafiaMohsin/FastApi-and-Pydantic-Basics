from pydantic import BaseModel, EmailStr,computed_field
from typing import List,Dict

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    height: float
    married: bool  = False
    allergies: List[str] = None
    contact_details: dict[str,str] = None

    @computed_field
    @property
    def bmi(self) -> float:
        height_m = self.height / 100  # convert cm to meters
        bmi_value = self.weight / (height_m ** 2)
        return round(bmi_value, 2)

        

def insert_patient(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("Inserting patient into the database...")
def update_patient(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.bmi)
    print("Updating patient into the database...")
patient_info = {'name': 'John Doe','email': "abc@gmail.com", 'age': '40','weight': 80.5,"height": 53,'contact_details': {'phone': '123-456-7890', 'address': '123 Main St'}}

patient1 = Patient(**patient_info)  # validation -> type coercion
update_patient(patient1)