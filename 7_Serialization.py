from pydantic import BaseModel


class Address(BaseModel):

    city : str
    state : str
    pin : str 

class Pataient(BaseModel):

    name: str
    age : int
    gender : str = 'Male'
    address : Address

address_dict  = {'city' : 'Sambhajinagar', 'state' : 'Maharashtra', 'pin' : '431116'}

address1 = Address(**address_dict)

patient_dict = {'name' : 'Suyog', 'gender' : 'Male', 'age' : 23, 'address' : address1}

patient1 = Pataient(**patient_dict)

temp1 = patient1.model_dump()  # converts or serialzies to dict
print(temp1)
print(type(temp1))

temp2 = patient1.model_dump_json() # converts or serialzies to Json whose python type is str
print(temp2)
print(type(temp2))

temp3 = patient1.model_dump(include=['name', 'gender'])
print(temp3)
print(type(temp3))

temp4 = patient1.model_dump(exclude = {'address':['state']})  #exclude_unset = True is a parameter which dosent exclude the values which are not present
print(temp4)
print(type(temp4))

