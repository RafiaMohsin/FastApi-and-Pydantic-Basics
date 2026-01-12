from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name: str
    gender: str = 'Male'
    age: int
    address: Address
def insert_patient(patient: Patient):

    print(patient.name)
    print(patient.address)
    print("Inserting patient into the database...")

address_dict = {'city': 'New York', 'state': 'NY', 'pin': '10001'}

adress1 = Address(**address_dict)
patient_info = {'name': 'John Doe', 'age': 30, 'address': adress1}
patient1 = Patient(**patient_info)
temp = patient1.model_dump(exclude_unset=True)  # This will output the model in a dictionary format

print(temp)
print(type(temp))  # This will confirm that the output is indeed a dictionary