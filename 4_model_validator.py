from pydantic import BaseModel, EmailStr, AnyUrl,Field ,field_validator, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: str
    email : EmailStr
    age : int
    weight : float
    married : bool
    allergies : List[str]
    contact_details : Dict[str,str]

    @model_validator(mode = 'after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('patient older than 60 must have emergency contact number')
        else:
            return model 


def update_patient(patient:Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)



patient_info = {'name' : 'Suyog','email' : 'abcd@hdfc.com', 'age' : '64', 'weight' : 78.6, 'married': False, 
'allergies' : ['peanut', 'dust'], 'contact_details' : {'phone': '1234567890', 'email' : 'personal@gmail.com', 'emergency' : '1231231231' }}

patient1 = Patient(**patient_info) # validation -> type coercion -> conversion of a value from one data type to another

update_patient(patient1)

