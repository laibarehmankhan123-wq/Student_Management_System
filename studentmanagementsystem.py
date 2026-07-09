import json
class Student:
   
    def __init__(self,name,age,rollnum,cgpa):
        self.name=name
        self.age=age
        self.rollnum=rollnum
        self.cgpa=cgpa
       
    def display_info(self):
       print(f"Name: {self.name}")
       print(f"Age: {self.age}")
       print(f"Rollnumber: {self.rollnum}")
       print(f" CGPA: {self.cgpa}")

    def to_dict(self):
      return {
          "Name":self.name,
          "Age":self.age,
          "Roll number":self.rollnum,
          "CGPA":self.cgpa
       }
              


class StudentManagementSystem:
     def __init__(self):
         self.students=[]
         self.load_students()
         
  
     
     def intro(self):
         print("|||<------|Student Management|------>|||")
         print("1. Add Student")
         print("2. View Students") 
         print("3. Search Student")
         print(" 4. Delete Student")
         print(" 5. Update Student")
         print(" 6. Exit")
    
    
     def add(self):
           name=input("Enter the name:")
           age=int(input("Enter the age: "))
           rollnum=int(input("Enter the rollnum: "))
           cgpa=float(input("Enter the cpga: "))
           new_student=Student(name,age,rollnum,cgpa) 
           self.students.append(new_student)
           self.save_students()
           print("Student added successfully!")
    
    
     def view(self):
          print("Viewing the Student:")
          for student in self.students:
            student.display_info()
     
     
     
     def search(self):
        search_rollnum=int(input("Enter the roll number of the student you wanna search: "))
        found = False
        for student in self.students:
            if search_rollnum==student.rollnum:
                print("Student data: ")
                student.display_info()
                
                found = True
                break
        if not found:
                print("Invalid Roll number!")
        
   
   
     def delete(self):
       deleted = False
       rollnum = int(input("Enter the roll number of the student you want to delete: "))

       for student in self.students:
        if student.rollnum == rollnum:
            self.students.remove(student)
            self.save_students()
            deleted = True
            break

       if deleted:
        print("Student deleted successfully!")
       else:
        print("Student not found!")
     
    
    
     def update(self):
         updated = False
         update_rollnum = int(input("Enter the roll number of the student you want to update: "))
         for student in self.students:
          if update_rollnum == student.rollnum:
            user_choice = int(input(
                "1. Name\n"
                "2. Age\n"
                "3. CGPA\n"
                "Enter your choice: "
            ))
            if user_choice == 1:
                student.name = input("Enter the new name: ")
                self.save_students()
            elif user_choice == 2:
                student.age = int(input("Enter the new age: "))
                self.save_students()
            elif user_choice == 3:
                student.cgpa = float(input("Enter the new CGPA: "))
                self.save_students()
            else:
                print("Invalid choice!")

            updated = True
            break
         if updated:
          print("Student updated successfully!")
         else:
          print("Student not found!")
     
     
     def save_students(self):
        student_data=[]
        for student in self.students:
           student_data.append(student.to_dict())
        with open("students.json","w") as file:
            json.dump(student_data,file)
    


     def load_students(self):
        try:
           with open("students.json", "r") as file:
            student_data = json.load(file)

           for student in student_data:
            new_student = Student(
                student["Name"],
                student["Age"],
                student["Roll number"],
                student["CGPA"]
            )
            self.students.append(new_student)
        except FileNotFoundError:
                         print("File could not be found.")
             
system=StudentManagementSystem()

         
while True:
    system.intro()  
    choice=int(input("Enter your choice: "))
    if choice==1:
      system.add()
    elif choice==2:
       system.view()
    elif choice==3:
        system.search()
    elif choice==4:
        system.delete()
    elif choice==5:
        system.update()
    elif choice==6:
        break
    else: 
        print("Enter the valid choice!")


