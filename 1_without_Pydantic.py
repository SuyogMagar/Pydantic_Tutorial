def insert_patent_data(name: str,age:int):
    if type(name) == str and type(age) == int:
        if age < 0:
            raise ValueError('Age cannot be negative')
        else:
            print (name)
            print (age)
            print('inserted into database')
                
    
    else:
        raise ValueError('Invalid data types for name or age')

insert_patent_data('John Doe', 30)