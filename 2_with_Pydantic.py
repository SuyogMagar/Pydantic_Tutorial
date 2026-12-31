from pydantic import BaseModel , EmailStr, AnyUrl, Field
from typing import List,Dict, Optional, Annotated

class Patient(BaseModel):


    name :Annotated[str,Field(max_length=50, title = 'Name of the Patient', description="Should be less than 50 char", examples=['suyog','magar'])]
    
    age : int
    email : EmailStr  # Email Format String
    LinkedIn : Optional[AnyUrl] = None # Takes Valid URl
    
    weight : Annotated[float ,Field(gt = 0, lt = 500, strict=True)]
    
    married: Annotated[bool,Field(default = None, description='Married or not')]
    allergies: Optional[List[str]] = Field(max_length=5)  
    # Optional used to define the field as optional, so if theres no value than the default answer will be None.
    # We didnt Simiply put 'list' because than we wouldnt be able to control the data types inside that list
    contact_details : Dict[str,str] # Similary we didnt use dict because we want the keys and values to be of String


def insert_patient_data(patient : Patient):
    print(patient.name)
    print(patient.age)
    print('inserted into database')
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    


def update_patient_data(patient : Patient):
    print(patient.name)
    print(patient.age)
    print('updated into database')



patient_info = {'name' : 'Suyog', 'age' : 23,'email' : 'abcd@gmail.com', 'weight' : 78.6, 'married': False, 'allergies' : ['peanut', 'dust'], 'contact_details' : {'phone': '1234567890', 'email' : 'abcd@gmail.com' }}

patient1 = Patient(**patient_info) # patient1 is a object of class Patient


insert_patient_data(patient1)
update_patient_data(patient1)