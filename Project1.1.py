#
class Employees():
    def __init__(self,name,id,age,salary):
        self.Name=name
        self.id=id
        self.Age=age
        self.salary=salary
    def display(self):
        print(f'Name of Employees: {self.Name}\nId Of Employees: {self.id}\nAge Of Employee: {self.Age}\nSalary of Employee: {self.salary}')
    

E1=Employees('Ankit',100,24,120000)
E2=Employees('Ajay',101,34,34000)
E3=Employees('Ritik',103,21,14000)
E4=Employees('Ronak',104,31,34000)   
E5=Employees('Rohit',105,41,44000) 
E6=Employees('Vijay',106,51,54000) 
E7=Employees('Gaura',107,21,45000) 
E8=Employees('Mukesh',108,19,43000) 
E9=Employees('Loki',109,54,23000) 
E10=Employees('Tony',110,33,45000) 
A1=[E1,E2,E3,E4,E5,E6,E7,E8,E9,E10] 
#NOW 


while True:
    print('Enter 1 for access all the employees: \n'\
          'Enter 2 for Print and count all employees with age <30 years : \n'\
          'Enter 3 for print the the details of the employee with highest and least salary: \n'\
          'Enter 4 for Search whether an employee is avilable or not by id: \n'\
          'Enter 5 for Search whether an employee is available or not by name: \n'\
          'Enter 6 for Count and print all the employees whose salary is more than average: \n'\
          'Enter 7 for exit ')
    choice=int(input('Enter Your Choice: '))
    if choice==1:
        print('=='*20)
        for i in A1:
            i.display() 
            print('=='*20)
        print('=='*20)
    elif choice==2:
        print('=='*20)
        count=0
        for i in A1:
            if i.Age<30:
                count+=1
                i.display()
        print('Total count: ',count)       
        print('=='*20)
    elif choice==3:
        print('=='*20)
        biggest=A1[0]
        smallest=A1[0]
        for i in A1:
            if i.salary>biggest.salary:
                biggest=i
            if i.salary<smallest.salary:
                smallest=i
        print('Highest salary employee details here.........')
        print('=='*20)
        biggest.display()
        print('=='*20)
        print(f'Lowest  salary employee details here........')
        print('=='*20)
        smallest.display()

        # max=0
        # for i in range(len(A1)-1):
        #     if max>A1[i].salary:
        #         max=max
        #     else:
        #         max=A1[i].salary
        # A1[i].display()
            # if A1[i].salary>A1[i+1].salary:
            #     max=A1[i].salary
            # else:
            #     max=A1[i+1].salary
            
        # print('Max salary in all the employees: ',max)
        # print('=='*20)

        # min=0
        # for i in range(len(A1)-1):
        #     if A1[i].salary<A1[i+1].salary:
        #         min=A1[i].salary
        #     else:
        #         min=A1[i+1].salary
        #     A1[i].display() 
        # print('Min salary in all the employees: ',min)        
        print('=='*20)
    elif choice==4:
        print('=='*20)
        Emp_id1=int(input('Enter a employee id here: '))
        for i in range(len(A1)):
            if Emp_id1==A1[i].id:
                A1[i].display()
                break
        else:
            print('Any Employee is not present which have this id is issued...')



        print('=='*20)
    elif choice==5:
        print('=='*20)
        Emp_name=input('Enter a employee name here: ')
        for i in range(len(A1)):
            if Emp_name==A1[i].Name:
                A1[i].display()
                break
        else:
            print('Employee is not present with this name....')
        print('=='*20)
    elif choice==6:
        print('=='*20)
        add=0
        for i in A1: 
            add+=i.salary
        avg=add//len(A1)
        print('print average is: ',avg)
        for i in A1:
            if avg<i.salary:
                i.display()
        print('=='*20)
    elif choice==7:
        print('=='*20)
        print('Thank You for Visiting....')
        print('=='*20)
        break
    else:
        print('=='*20)
        print('Invalid Choice please enter again...')
        print('=='*20)
