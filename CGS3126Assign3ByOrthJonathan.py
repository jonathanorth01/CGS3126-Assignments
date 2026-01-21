# This is Assignment 3 of CGS3126 by Jonathan Orth

# Task 2: display Hello World
print ("Hello World")

# Task 3: display more text about learning Python
print ("Having learned to display hello world in Python, I now have the rite of passage to learn Python")
print ("I am excited to be learning Python")
print ("Tech companies these days are looking for Python skills")

# Task 4: Get user name, age, weight and height and store those values in appropriate variables
userName = "Null"
userAge = 0
userWeight = 0.0
userHeight = 0.0

userName = input("Please type your name: ")
userAge = int(input("Please type your age: "))
userWeight = float(input("Please type your weight: "))
userHeight = float(input("Please type your height: "))

# Task 5: display the user's name, age, weight and height
print("Hello",userName)
print("You are",userAge, "years old")
print("Your weight is",userWeight, "pounds")
print("Your height is",userHeight, "inches")

# Task 6: calculate the user's BMI and display the result
userBMI = 0.0
userBMI = (userWeight/userHeight**2)*703
print("Your BMI is",userBMI)

''' Task 7: create a list of items inside a wallet.
Print the whole list
Print the 3rd item in the list
Print the last item
Print the 3rd and 4th item
Change Credit Cards to CC
Add Family Photo to the list
Print the list with these changes
Delete Business Cards using del and .pop functions
Sort the list without changes the original version
Sort the list while changing the original version'''
lstWalletItems = ["Bills","Change","Business Cards","Credit Cards","Drivers License"]
print(lstWalletItems)
print(lstWalletItems[2])
print(lstWalletItems[-1])
print(lstWalletItems[2:4])
lstWalletItems[3] = "CC"
lstWalletItems.append("Family Photo")
print(lstWalletItems)
del lstWalletItems[2]
print(lstWalletItems)
lstWalletItems.insert(2, "Business Cards")
print(lstWalletItems)
lstWalletItems.pop(2)
print(lstWalletItems)
print(sorted(lstWalletItems))
lstWalletItems.sort()
print(lstWalletItems)

# Task 8: Create a tuple for the 12 months of the year and display the 6th and 12th months
tpleMonths = ("January","February","March","April","May","June","July","August","September","October","November","December")
print(tpleMonths)
print("The 6th month of the year is",tpleMonths[5])
print("The 12th month of the year is",tpleMonths[11])

# Task 9: creat two dictionaries using two different methods and display both dictionaries
dictMovies = {"DVD001":"The Sound of Music","DVD002":"Jaws","DVD003":"Incredibles-2"}
dictMovies2 = dict(DVD001 = 'The Sound of Music',DVD002 = 'Jaws',DVD003 = 'Incredibles-2')
print(dictMovies)
print(dictMovies2)

''' Task 10: Use a for loop
Loop through every item in lstWalletItems
Loop through every month in tpleMonths
Loop through every DVD,Movie in dictMovies'''
for item in lstWalletItems:
    print(item)
for month in tpleMonths:
    print(month)
for DVD,Movie in dictMovies.items():
    print(DVD,Movie)