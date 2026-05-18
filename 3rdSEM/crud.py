#Lists Operations
#Create
list1=[10,20,30,40,50]

marks=[]
input1=int(input("Enter the marks of subject 1: "))
marks.append(input1)

input2=int(input("Enter the marks of subject 2: "))
marks.append(input2)

input3=int(input("Enter the marks of subject 3: "))
marks.append(input3)
print(marks)

#Read
first_item= list[0]
print(first_item)

#Update
#1.Update at the end of the list
list1.append(55)
print(list1)

#2.Alter the existing item in the list
list1[0]=90
print(list1)

#Delete
#1.Delete using the value
names=['Alice','Bob','Charlie']
names.remove('Bob')
print(names)

#2.Delete using the index
names=['Alice','Bob','Charlie']
names.pop(1)
print(names)

#3.Delete the entire list
names=['Alice']
names.clear()
print(names)  # Output will be an empty list

names=['Bob']
names.clear()
print(names)  # Output will be an empty list

#Check the no of items in the list
names=[1,2,3,4,5]
print(len(names))

#Dictionary Operations
#Create
bio_data={
    "name":"John",
    "age":30,
    "profession":"Engineer",
    "salary":5000,
    "is_married":False
    }
#Read
name=bio_data["name"]
print(name)

age=bio_data.get("age")
print(age)

#Update
#1.Add a new element
name["country"]="USA"
print(name)

#2.Alter the existing element
bio_data["name"]="another_name"
print(bio_data)

