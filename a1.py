class employee:
    pass
increment = 1.5
a = employee()
b = employee()

a.fname = "a"
a.lname = "A"
a.salary = 44000
b.fname = "b"
b.lname = "B"
b.salary = 44000

def increase(self):
    self.salary = int(self.salary * self.increment)
print(a.lname,a.salary)
