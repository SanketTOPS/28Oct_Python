import pandas

stdata={
    'id':[1,2,3,4,5],
    'name':['sanket','ashok','gopal','hardik','darshan'],
    'city':['rajkot','ahmedabad','pune','mumbai','surat']
}

#print(stdata)
"""pd=pandas.DataFrame(stdata)
print(pd)"""

# ------------------------ #
pd=pandas.read_excel('data.xlsx')
print(pd.to_string())
