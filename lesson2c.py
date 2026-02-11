# dictionary

person={
    'first_name': 'Crispus',
    'last_name': 'Chui',
    'age': 24,
    'salary': 50000,
    'city': 'Nairobi',
    
    'favourite_colors': ('blue', 'green', 'black')
}

print(person)

# accesssing items on dictionary
print(person['first_name'])
print(person['age'])
print(person['salary'])
print(person['favourite_colors'][0])


# updating items on dictionary
person['age']=25
person['salary']=20000
person['first_name']='Crispus'

print(person)

# adding items to dictionary
person['passport']='K12345678'
person['ID']=12345678
print(person)

# deleting items from dictionary
del person['last_name']
del person['first_name']
del person['age']
print(person)

person['name']='joney Doe'

person['hobbies']=('coding', 'reading', 'gaming')

print(person)