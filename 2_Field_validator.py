from pydantic import BaseModel, EmailStr, AnyUrl,Field,field_validator
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool  = False
    allergies: List[str] = None
    contact_details: dict[str,str] = None

    @field_validator('email')
    @classmethod
    def validate_email_domain(cls, value):
        valid_domains = ['gmail.com', 'yahoo.com', 'outlook.com']
        domain_part = value.split('@')[-1]
        if domain_part not in valid_domains:
            raise ValueError('Not a valid email domain')
        return value
    @field_validator('name',mode="after")
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    @field_validator('age',mode="after")
    @classmethod
    def validate_age(cls, value):
        
        if 0 < value < 100:
            return value
        else:
            raise ValueError("Age must be between 1 and 100")
        

def insert_patient(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("Inserting patient into the database...")
def update_patient(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.email)
    print("Updating patient into the database...")
patient_info = {'name': 'John Doe','email': "abc@gmail.com", 'age': '40','weight': 80.5, 'contact_details': {'phone': '123-456-7890', 'address': '123 Main St'}}

patient1 = Patient(**patient_info)  # validation -> type coercion
update_patient(patient1)