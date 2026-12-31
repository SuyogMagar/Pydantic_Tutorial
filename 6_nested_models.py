from pydantic import BaseModel


class Address(BaseModel):

    city : str
    state : str
    pin : str 

class Pataient(BaseModel):

    name: str
    age : int
    gender : str
    address : Address

address_dict  = {'city' : 'Sambhajinagar', 'state' : 'Maharashtra', 'pin' : '431116'}

address1 = Address(**address_dict)

patient_dict = {'name' : 'Suyog', 'gender' : 'Male', 'age' : 23, 'address' : address1}

patient1 = Pataient(**patient_dict)

print(patient1)
print(patient1.name)
print(patient1.age)
print(patient1.address.pin)
print(patient1.address.city)