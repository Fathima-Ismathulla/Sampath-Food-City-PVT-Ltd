import matplotlib.pyplot as plt
import pandas as pd
from abc import ABC ,abstractmethod

class Admin:
    count=0
    def __init__(self,un,pw):
        if(Admin.count==0):
            self.username=un
            self.password=pw
            Admin.count=Admin.count+1
        else:
            print("Admin already Exists")

    def logon(self):
        un=input("Enter User name: ")
        pw=input("Enter Password: ")

        if(un==self.username and pw==self.password):
            s1=StrategySelector()
            s1.openMenu()

        else:
            print("Incorrect Username and Password..")

class StrategySelector:
    def openMenu(self):
        while(True):
            print("1 - Analysis by Branch")
            print("2 - Weekly Analysis")
            print("3 - Price Analysis")
            print("4 - Product Preference Analysis")
            print("5 - Distribution Analysis")
            print("6 - Exit")

            choice=int(input("Enter Choice : "))

            if(choice<1 or choice>6):
                print("Invalid Choice")

            else:
                ps=ProcessStrategy()
                if(choice==1):
                    BAobj=BranchAnalysis()
                    ps.executeStrategy(BAobj)
                elif(choice==2):
                    WAobj=WeeklyAnalysis()
                    ps.executeStrategy(WAobj)
                elif(choice==3):
                    # PriceAnalysis
                    PAobj=PriceAnalysis()
                    ps.executeStrategy(PAobj)
                elif(choice==4):
                    # ProductPreferenceAnalysis
                    PPAobj=ProductPreferenceAnalysis()
                    ps.executeStrategy(PPAobj)
                elif(choice==5):
                    # DistributionAnalysis
                    DAobj=DistributionAnalysis()
                    ps.executeStrategy(DAobj)
                elif choice == 6:
                    print("Exiting...")
                    break
            
class ProcessStrategy:
    def executeStrategy(self,analysis_object):
        analysis_object.performAnalysis()

class Analysis(ABC):
    @abstractmethod
    def performAnalysis(self):
        pass

class BranchAnalysis(Analysis):
    def performAnalysis(self):
        #load data set in to pandas frame
        df=pd.read_csv('enroll.csv')
        result=df.groupby('Branch')['NoOfStudents'].sum().reset_index()
        print(result)

        #barchart
        plt.bar(result['Branch'],result['NoOfStudents'],color=['red','yellow','green'])
        plt.xlabel('Branches')
        plt.ylabel("Registrations ")
        plt.title("Registration Analysis of Branch")
        plt.show()

class WeeklyAnalysis(Analysis):
    def performAnalysis(self):
        df = pd.read_csv("enroll.csv")
        day1 = int(input("Enter starting day of the week: "))
        day2 = day1 + 6
    # Filter records within the week range
        filtered = df.loc[(df['Day'] >= day1) & (df['Day'] <= day2)]
        result = filtered.groupby('Branch')['NoOfStudents'].sum().reset_index()
        print(result)
        plt.bar(result['Branch'], result['NoOfStudents'], color='blue')
        plt.xlabel("Branches")
        plt.ylabel("Registrations")
        plt.title("Weekly Analysis by Branch")
        plt.show()

class PriceAnalysis(Analysis):
    def performAnalysis(self):
        df = pd.read_csv("enroll.csv")
        result = df.groupby('Course')['Price'].mean().reset_index()
        print(result)
        plt.bar(result['Course'],result['Price'], color=['skyblue','magenta','cyan'])
        plt.xlabel("Courses")
        plt.ylabel("Registrations")
        plt.title("Price Analysis of Course")
        plt.show()

class ProductPreferenceAnalysis(Analysis):
    def performAnalysis(self):
        df = pd.read_csv("enroll.csv")
        result = df.groupby('Course')['NoOfStudents'].sum().reset_index()
        plt.bar(result['Course'],result['NoOfStudents'], color='purple')
        print(result)
        plt.xlabel("Course")
        plt.ylabel("Registrations")
        plt.title("Product Preference Analysis of Courses")
        plt.xticks(rotation=45)
        plt.tight_layout() 
        plt.show()

class DistributionAnalysis(Analysis):
    def performAnalysis(self):
        df = pd.read_csv("enroll.csv")
        result = df.groupby('Branch')['NoOfStudents'].sum().reset_index()
        plt.bar(result['Branch'],result['NoOfStudents'], color='gold')
        plt.xlabel("Branches")
        plt.ylabel("Registrations")
        plt.title("Distribution Analysis of Branch")
        plt.show()

#main
a1=Admin("HND100","1234")
a1.logon()

         










        
