class employee:
    
    def __init__(self,empid=None,empname=None,empsalary=None):
        self.empid = empid
        self.empname = empname
        self.empsalary = empsalary
        
    def setempid(self,empid):
        self.empid = empid
        
    def setempname(self,empname):
        self.empname = empname
        
    def setempsalary(self,empsalary):
        self.empsalary = empsalary

    def getempid(self):
        return self.empid
    
    def getempname(self):
        return self.empname
    
    def getempsalary(self):
        return self.empsalary
    
t1 = employee()
t2 = employee(1,"ashish",2500000)
t3 = employee()

t3.setempname("ASHISH")
t3.setempsalary(30000000)
t3.setempid(2)


print(t1.getempid(),t1.getempname(),t1.getempsalary())
print(t2.getempid(),t2.getempname(),t2.getempsalary())
print(t3.getempid(),t3.getempname(),t3.getempsalary())



