from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address: Address
def insert_patient(patient: Patient):

    print(patient.name)
    print(patient.address)
    print("Inserting patient into the database...")

address_dict = {'city': 'New York', 'state': 'NY', 'pin': '10001'}

adress1 = Address(**address_dict)
patient_info = {'name': 'John Doe','gender':'male', 'age': 30, 'address': adress1}
patient1 = Patient(**patient_info)
insert_patient(patient1)