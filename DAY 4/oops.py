class student:
    def_init_(self,name,age,marks):
       self.name=name 
       self.age=age
       self.marks=marks
       
    def get_details(self):
        print("the student name is",self.name,"mark",self.mark)
e1 = student("navi",27,85)
e2 = student("nith",28,90)
e1.get_details()
e2.get_details()