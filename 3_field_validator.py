from pydantic import BaseModel, EmailStr, AnyUrl,Field ,field_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: str
    email : EmailStr
    age : int
    weight : float
    married : bool
    allergies : List[str]
    contact_details : Dict[str,str]

    @field_validator('email', mode='after') # by Default the mode is after
    @classmethod
    def email_validator(cls, value):
        
        valid_domains = ['hdfc.com', 'icici,''.com']
        #abc@gmail.com
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a Valid Domain value')
        return value

    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()

    @field_validator('age', mode = 'after') # Gets String 23 becouse its before type coercion
    @classmethod
    def check_age(cls,value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError("age should be b/w 0 and 100")

def update_patient(patient:Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)



patient_info = {'name' : 'Suyog','email' : 'abcd@hdfc.com', 'age' : '23', 'weight' : 78.6, 'married': False, 'allergies' : ['peanut', 'dust'], 'contact_details' : {'phone': '1234567890', 'email' : 'personal@gmail.com' }}

patient1 = Patient(**patient_info) #validation -> type coercion -> conversion of a value from one data type to another

update_patient(patient1)