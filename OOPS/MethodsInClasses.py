class Student:
   def __init__(self , name , course , cgpa):
      self.name=name
      self.course=course
      self.cgpa=cgpa

s1=Student("Mayank" , "BCA" , 9.0)  
s2=Student("Rahul" , "Btech" , 8.0)
print(s1.name,s1.cgpa,s1.course)
print(s2.name,s2.cgpa,s2.course)


