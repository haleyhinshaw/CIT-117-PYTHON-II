# Haley Hinshaw
# Assignment: SQL and Python
# Share what you liked about this assignment.   I liked connecting SQL and Python to create databases.
# Share what you struggled with.  I was wondering why the output continued to be incorrect even though I thought I was done debugging my code. I realized I needed to delete the database file created by the previous run.      
# In your own words describe how decoration works & how it helps coders write better code? Decorators wrap a function to add to or change the way they work without altering the core functionality. They help keep the code clean and easy to understand.
# How do the DDL and DML statements work and how did you use them? DDL creates database structures—I used CREATE TABLE to set up Employee, Pay, and SocialSecurityMin. DML controls the data inside the tables—I used INSERT to load the text file records and SELECT to pull the report data.
# How do the SQL Select Joins work in the code? The SELECT statement starts with Pay and uses JOINs to match rows between tables: joining Employee on EmployeeID brings in each person's name, and joining SocialSecurityMin on Year matches each pay record to that year's minimum threshold.
# Share the top 2 things learned in this assignment:
# 1. How to use SQL queries in conjunction with Python. 
# 2. How to use slice to skip header rows.

import sqlite3
# Check if table already exists and if not, create it
def createTables(dbConnection):
    bTableAlreadyExists = False
    try:
        dbConnection.execute("CREATE TABLE Employee(EmployeeID integer PRIMARY KEY, Name text)")
        dbConnection.execute("CREATE TABLE Pay(EmployeeID integer, Year integer, Earnings real)")
        dbConnection.execute("CREATE TABLE SocialSecurityMin(Year integer, Minimum real)")                     
    except sqlite3.OperationalError:
        bTableAlreadyExists = True
        print("Tables already exist.")

    return bTableAlreadyExists




# Read the file

def getDataFromFile(sFileName):
    fDataFile = open(sFileName, "r")
    sAllData = fDataFile.read()
    fDataFile.close()

    lstAllData = sAllData.split("\n")
    return lstAllData

# Load the data into the tables

def loadData(dbConnection, dbCursor):

    iRowsLoaded = 0
# Employee Data
    lstEmployeeData = getDataFromFile("Employee.txt")
    for sRecord in lstEmployeeData[1:]:
        if sRecord.strip() == "":
            continue
        lstRecordSplit = sRecord.split(",")
        iEmpId = int(lstRecordSplit[0].strip())
        sName = lstRecordSplit[1].strip().title()
        
        # Insert into table
        sInsertStatement = f"INSERT INTO Employee(EmployeeID, Name) VALUES({iEmpId}, '{sName}');"
        dbCursor.execute(sInsertStatement)
        iRowsLoaded += 1

        
# Pay Data

    lstPayData = getDataFromFile("Pay.txt")
    for sRecord in lstPayData[1:]:
        if sRecord.strip() == "":
            continue
        lstRecordSplit = sRecord.split(",")
        iEmpId = int(lstRecordSplit[0].strip())
        iYear = int(lstRecordSplit[1].strip())
        fEarnings = float(lstRecordSplit[2].strip())

        # Insert into table
        sInsertStatement = f"INSERT INTO Pay(EmployeeID, Year, Earnings) VALUES({iEmpId}, {iYear}, {fEarnings});"
        dbCursor.execute(sInsertStatement)
        iRowsLoaded += 1

# Social Security Minimum Data

    lstMinSSData = getDataFromFile("SocialSecurityMinimum.txt")
    for sRecord in lstMinSSData[1:]:
        if sRecord.strip() == "":
            continue
        lstRecordSplit = sRecord.split(",")
        iYear = int(lstRecordSplit[0].strip())
        fMinimum = float(lstRecordSplit[1].strip())

        sInsertStatement = f"INSERT INTO SocialSecurityMin(Year, Minimum) VALUES({iYear}, {fMinimum});"
        dbCursor.execute(sInsertStatement)
        iRowsLoaded += 1

    dbConnection.commit()
    print(f"Rows: {iRowsLoaded} parsed/sliced and imported into tables.")
        
# Join tables and print eligibility report

def printEligibility(dbCursor):

    sSelectStatement = """
        SELECT e.Name, p.Year, p.Earnings, s.Minimum
        FROM Pay p
        JOIN Employee e ON p.EmployeeID = e.EmployeeID
        JOIN SocialSecurityMin s ON p.Year = s.Year
        ORDER BY e.Name, p.Year
    """
    dbCursor.execute(sSelectStatement)
    lstRows = dbCursor.fetchall()

    print(f"{'Employee Name':<20} {'Year':<8} {'Earnings':>14} {'Minimum':>14} {'Include':>10}")
    for sName, iYear, fEarnings, fMinimum in lstRows:
        sInclude = "Yes" if fEarnings >= fMinimum else "No"
        print(f"{sName:<20} {iYear:<8} {fEarnings:>14,.2f} {fMinimum:>14,.2f} {sInclude:>8}")

def main():

    dbConnection = sqlite3.connect("retirement.db")
    dbCursor = dbConnection.cursor()
    bTableAlreadyExists = createTables(dbConnection)
    
    if bTableAlreadyExists == False:
        loadData(dbConnection, dbCursor)

    printEligibility(dbCursor)
    dbConnection.close()

main()

        
    
