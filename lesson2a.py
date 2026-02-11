
# lists are mutable
# represented using square brackets []

cars=['Honda','Subaru','Surf','BMW','Toyota','Niassan','V8']
print(cars)

# selecting items from a list
print(cars[1]) 
print(cars[5])
print(cars[3])

# slicing a list
print(cars[1:4])
print(cars[3:6])
print(cars[1:5])
print(cars[2:])

# adding items

cars.append('Mercedes')
print(cars)

cars.insert(2,'Lexus')
print(cars)

cars.insert(4,'Audi')
print(cars)