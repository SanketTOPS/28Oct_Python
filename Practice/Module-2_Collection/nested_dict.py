stdata={'id':[1,2,3],
        'name':['sanket','nirav','gopal'],
        'sub':['php','python','java']}

#print(stdata)
#print(stdata['name'])
#print(stdata['name'][0])

"""for i in stdata.items():
    print(i)"""


for i,j in stdata.items():
    print(i,j[0])
