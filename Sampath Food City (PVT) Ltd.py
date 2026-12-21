
import matplotlib.pylab as plt
import pandas as pd
from abc import ABC, abstractmethod
from datetime import datetime

class Analysis(ABC):
    @abstractmethod
    def performAnalysis(self):
        pass
    
class BranchAnalysis(Analysis):
    def performAnalysis(self):
        # load data set into panda frame
        df = pd.read_csv(r'D:\New folder\Python\Sampath Food City (PVT) Ltd.csv')
        # summarize filtered data to find total quantity for each branch
        result = df.groupby('Branch')['Quantity'].sum().reset_index()#NoOfProducts
        print("\n=====================")
        print("MONTHLY SALES SUMMARY")
        print("_____________________\n")
        print(result.to_string(index=False))  # print summary with propper formating
        # Draw Bar Chart - Branches for X Axis, Total Quantities for Y Axis
        plt.bar(result['Branch'], result['Quantity'], width=0.6) #NoOfProducts
        plt.xlabel("Branches")
        plt.ylabel("Sales")
        plt.title("Sales Analysis By Branch")
        plt.show()
        
class WeeklyAnalysis(Analysis):
    def performAnalysis(self):
        # load data file into panda frame
        df = pd.read_csv(r'D:\New folder\Python\Sampath Food City (PVT) Ltd.csv')
        try:
            # input first day of the week
            day1 = int(input("\nEnter starting day of the week (1-31):| "))
            if day1<1 or day1>31:
                raise ValueError
        except ValueError:
            print("Invalid input! Please enter a valid day between 1 and 31.")
        # filter data for 7 days starting from input day
        day2 = day1 + 6
        filtered_df = df.loc[(df['Date'] >= day1) & (df['Date'] <= day2)]#Day
        # add up enroll quantities for each branch
        result = filtered_df.groupby('Branch')['Quantity'].sum().reset_index()
        # display summary result in tabular form
        print("\n=====================")
        print("WEEKLY SALES SUMMARY")
        print("_____________________\n")
        print(result.to_string(index=False))
        # draw bar chart - branches for X axis, quantities for Y axis
        plt.bar(result['Branch'], result['Quantity'], width=0.6 )
        plt.xlabel("Branches")
        plt.ylabel("Sales")
        plt.title("Weekly Sales Analysis By Branch")
        plt.show()

class PriceAnalysis(Analysis):
    def performAnalysis(self):
        # load data file into panda frame
        df = pd.read_csv(r'D:\New folder\Python\Sampath Food City (PVT) Ltd.csv')  # load data file into panda frame
        Item = input("\nEnter product name: | ")
        filtered_df = df.loc[(df['Item'] == Item)]#Products
        '''if filtered_df.empty:
            print(f"No data found for the product: {Item}")
            return'''
        x = filtered_df["Date"]
        y = filtered_df["Price (LKR)"]
        print("\n===============")
        print("PRICE ANALYSIS")
        print("_______________\n")
        print(filtered_df.to_string(index=False))
        #print(filtered_df)
        plt.plot(x, y, marker='o')
        plt.xlabel("Time Period")
        plt.ylabel("Price (LKR)")
        title = "Price Analysis of " +Item
        #title = (f"Price Analysis of  {Item}")
        plt.title(title)
        plt.show()

class PreferenceAnalysis(Analysis):
    def performAnalysis(self):
        # Load data file into pandas DataFrame
        df = pd.read_csv(r'D:\New folder\Python\Sampath Food City (PVT) Ltd.csv')
        result = df.groupby('Item')['Quantity'].sum().reset_index()
        print("\n============================")
        print(" PRODUCT PREFERENCE ANALYSIS")
        print("____________________________") 
        print(result.to_string(index=False))
        # Draw bar chart
        plt.bar(result['Item'], result['Quantity'], width=0.6 )
        plt.xlabel("Products")
        plt.ylabel("Sales")
        plt.title("Preference Analysis")       
        # Rotate x-axis labels
        plt.xticks(rotation=90)
        # Adjust layout to prevent clipping
        plt.tight_layout()
        plt.show()
        pass

class DistributionAnalysis:
    def performAnalysis(self):
        # load data file into panda frame
        df = pd.read_csv(r'D:\New folder\Python\Sampath Food City (PVT) Ltd.csv')
        result = df.groupby('Branch')[['Quantity','Price (LKR)','Date']].sum().reset_index()
        print("\n====================")
        print("DISTRIBUTION ANALYSIS")
        print("_____________________\n")
        print(result.to_string(index=False))
        # draw pie chart
        plt.pie(result["Quantity"], labels=result["Branch"], autopct='%1.1f%%')
        plt.title("Distribution Analysis of Enrollments")
        plt.show()

class ProcessStrategy:
    def executeStrategy(self, analysis_object):
        analysis_object.performAnalysis()

class StrategySelector:
    def openMenu(self):
        while (True):
            print("\n=========********=========")
            print("Sampath Food City (PVT)Ltd.")
            print("=========********=========\n")
            print("1 - Analysis By Branch")
            print("2 - Weekly Analysis of Sales")
            print("3 - Price Analysis of Products")
            print("4 - Item Preference Analysis")
            print("5 - Distribution Analysis of Enrollments")
            print("6 - Exit")
            print("")
            print("----------------------------")
            print("\n")
            try:
                choice = int(input("Enter Choice (1-6): [1|2|3|4|5|6] | "))
                if (choice < 1 or choice > 6):
                    raise ValueError
            except :
                print("Invalid Choice! Please enter a number between 1 and 6.")
                continue
            ps = ProcessStrategy()
            if (choice == 1):
                ba_object = BranchAnalysis()
                ps.executeStrategy(ba_object)
            if (choice == 2):
                wa_object = WeeklyAnalysis()
                ps.executeStrategy(wa_object)
            if (choice == 3):
                pa_object = PriceAnalysis()
                ps.executeStrategy(pa_object)
            if (choice == 4):
                pf_object = PreferenceAnalysis()
                ps.executeStrategy(pf_object)
            if (choice == 5):
                da_object = DistributionAnalysis()
                ps.executeStrategy(da_object)
            if (choice == 6):
                print("\nTank you for using the system.")
                print("Have a nice day :)")
                print("------------------------------")
                break

class Admin:
    count = 0
    def __init__(self, username, password):
        if (Admin.count == 0):
            self.username = username
            self.password = password
            Admin.count += 1
        else:
            print("Admin already exists")

    def logon(self):
        print("\n==========================")
        print("Welcome To SAMPATH PVT LTD")
        print("   Data Analysis System  ")
        print("--------------------------")
        un = input("Enter User Name: | ")
        pw = input("Enter Password: | ")
        if (un == self.username and pw == self.password):
            s1 = StrategySelector()
            s1.openMenu()
        else:
            print("Incorrect User Name OR Password")

# main
a1 = Admin("ESU","1234")
a2 = Admin ("esu","4321")#this line will print "Admin already exsist" and will not creat a new admin
a1.logon()
