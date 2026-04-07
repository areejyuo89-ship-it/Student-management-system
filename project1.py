#!/usr/bin/env python
# coding: utf-8

# In[5]:


import re
import os 
class parson:
    def __init__(self, name ,id):
        self.name = name
        self.__id = id

    def get_id(self):
        return self.__id
        
class student(parson):
    def __init__(self,name,id,grade):
        super().__init__(name,id)
        self.grade = grade
    
    def display(self):
        print(f"Name: {self.name} ,ID: {self.get_id()} , Grade: {self.grade}")

def load_students()
    students = []
    if os.path.exists(r"C:\Users\areej\OneDrive\Desktop\Project.txt"):
        with open(r"C:\Users\areej\OneDrive\Desktop\Project.txt","r") as f:
            for line in f:
                name, id, grade = line.strip().split(",")
                students.append(student(name, id, grade))
    return students
    

def save_students(students):
    with open(r"C:\Users\areej\OneDrive\Desktop\Project.txt","w") as f:
        for s in students:
            f.write(f"{s.name},{s.get_id()},{s.grade}\n") 


students = load_students()

while True:
    print("\n Student Manager ")
    print("1 Add new student")
    print("2 Show all students")
    print("3 Edit student info")
    print("4 Remove student")
    print("5 Exit")

    choice = input("Select an option: ")

    if choice == "1":
        name = input("Enter name: ")
        id = input("Enter ID: ")
        grade = input("Enter grade: ")

        if not re.search("[A-Za-z]+", name):
            print("Name must contain letters.")
            continue

        students.append(student(name, id, grade))
        save_students(students)

        
    elif choice == "2":
        if not students:
            print("No students found.")
        for s in students:
            s.display()

    elif choice == "3":
        id = input("Enter ID to update: ")
        for s in students:
            if s.get_id() == id:
                s.name = input("New name: ")
                s.grade = input("New grade: ")
                save_students(students)
                break

    elif choice == "4":
        id = input("Enter ID to remove: ")
        students = [s for s in students if s.get_id() != id]
        save_students(students)

    elif choice == "5":
        print("Goodbye")
        break

    else:
        print("Invalid option, try again.")






# In[ ]:





# In[ ]:




