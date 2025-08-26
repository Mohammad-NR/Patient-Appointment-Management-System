def ChoiceFunc():
    print("\n\t-----------------------------------------------")
    print("1.Add New patient  \t","2.Show all Recorded appointments")
    print("3.Delete an appointment ","4.Exit the program ")
    print("\t-----------------------------------------------")
    choice=int(input("Enter your choice: "))
    while (choice < 0 or choice > 5 ):
         print("\nInvalid choice re-try")
         choice=int(input("Enter your choice again : "))
    return choice

class Patient:
    
    def __init__(self,Name,Date,Time):
        self.Name=Name
        self.Date=Date
        self.Time=Time

    def Printing(self):
        return [self.Name,self.Date,self.Time]

Records=[]

def AddPatient(Name,Date,Time):
    PatientInfo  = Patient(Name,Date,Time)
    Records.append(PatientInfo.Printing())
    print("\n\t ** The patient has been added successfully **")

def DelPatient(Name,Date,Time):
    if(Records.count([Name,Date,Time]) == 0):
        print("\n\t ** The patient doesn't exist **")
    else:
        Records.remove([Name,Date,Time])
        print("\n\t ** The patient has been deleted successfully **")

while (True):
    chosen=ChoiceFunc() 
    if (chosen == 1):
        Name =input("Add The patient name: ")
        Date =input("Add The patient date: ")
        Time =input("Add The patient time: ")
        AddPatient(Name,Date,Time)
    elif (chosen == 2):
       print(Records)
    elif (chosen == 3):
        print("Please enter the patient name ,date and it's time")
        Name =input("Enter The patient name: ")
        Date =input("Enter The patient date: ")
        Time =input("Enter The patient time: ")
        DelPatient(Name,Date,Time)
    else:
        print("\n\t ** Thank you for using my programe, I'm  waiting for your return **")
        break    