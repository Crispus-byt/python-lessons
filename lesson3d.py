# logical operators

marks=80

if marks<=0 and marks>=20:
    print('FAILED  ')

elif  marks>=21 and marks<=40:
    print('BELOW AVERAGE')  

elif marks>=41 and marks<=50:
    print('AVERAGE')

elif marks>=51 and marks<=70:
    print('PASSED')   

elif marks>=71 and marks<=100:
    print('EXCELENT') 

else:
    print('Invalid marks')



