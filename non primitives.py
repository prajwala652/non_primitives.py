#curd 
#lists are multiple
#stores the orderes indexed values
#lists are dynamic
#lists are slower than tuples


# list1=[]
# # # list1[0]=1 #re-assign
# # # print(list1)
# # 
# list1=[1,2,3,4,5] #creating 
# print(list1)
# print(list1[1])

# list1[2]='hello' #updating element in the list
# print(list1)

# ip=list([1,2,3,4])
# print(ip)


#tuples-->
"""
immutable
to store the final data, we will use tuple
tuples executes faster than lists
tuples can accepts duplicates and heterogeneous data.
we can access the values from tuples using indexing because it will store values in ordered collection.
tuples are only readable.
curd--->c and r only applicable
"""


# tuple1=(1,2,3,'hello','hi','welcome') #creation is done
# print(tuple1) #reading
# print(tuple1[-3])
# #tuple1[2]="hiii" #trying to update,we can't update
# #print(tuple1)
# tuple2=([1,2]3,4) #now value inside the tuple can be updated

# print(tuple2[0][1])
# tuple2[0][1]='harish'

# print(tuple2)
#tuple3=('hello','welcome','python','sql')
#i want to add 'excel' into this tuple3

# convrted_list=list(tuple3)
# print(convrted_list)


# convrted_tuple3=tuple(convrted_list)
# print(convrted_tuple3)

# print(len(convrted_tuple3))
# del convrted_tuple3[2]
# print(convrted_tuple3)


"""
sets are used to store the unique values as a unordered collection.
whenever ew try to execute the set or print the values,it always gives the random order only especailly for string values.
in set every value has the hashing values for numbers-->number itself be the hashing value.
but for string hashing value will be generates randomly
we cant access elements in the set with indexing.so,we cant add values with indexing in sets like lists how  we do.
so we use union approach for adding two sets
we can use  for removing values from the set.
"""

# set1={1,2,3,'hello',4,3,2,'hello','hi'}


# # num1=1
# # value1='hello'
# # print(hash(num1))
# # print(hash(value1))

# print(set1)

# set1={2,40,4,50,67,4,8,82,90}
# print(set1)

# op=set1{108}#union
# print(op)
#num1=1
#value1='hello'
#print(hash(num1))
#print(hash(value1))


#print(set1)

#1.set to list
set1={1,7,'apple',8,10}
list1=list(set1)
print(list1)


#2.set to tuple
tuple1=tuple(set1)
print(tuple1)

"""
lists/tuples/sets are used to store like multiple persons,products,clours,books,students.
dictionaries is used to store full information of a particular persons,products,colours,books,students.
dictionaries will store these information/data in the form of a key-value pair.
so, that key-value pair can be said to be as a property.
should not allow duplicate keys.
key always should be in a string only
"""

#dict1={"key":"value"}
stud_info={"name":"prajwala","gender":"female","age":21,"education":"b.tech","mobile":9988744451,"skills":["python","sql","excel"]}
print(stud_info)
stud_info["role"]="analyst" #to add new property
del stud_info["mobile"] #removes mobile property
print(stud_info)

# print(stud_info["name"])
# print(stud_info.get("name"))

all_students_info=[{"name":"mounika","city":"NDP",
                    "address":{
                              "d.no":'15-45-85',
                              'streetname':'ambedkar-nagar',
                               'pincode':503212
                               }},
                   {'name':"shushanth","city":"NZB"},
                   {'name':"lucky","city":"nrml"}
                  ]

print(all_students_info[1]["city"])

#the student monohar is from bnglr
print(f"the students {all_students_info[1]['name']} is from {all_students_info[1]['city']}")

print(all_students_info[0]['address']['streetname'])