#This is Assignment 4 of CGS3126 by Jonathan Orth
print ("Assignment 4")
print ("Task 1 of printing done")
print ("\n")

#Task 2
print ("Task 2")
print ("Through this assignment, I will learn how to write functions")
print ("I will also learn how to call a function")
print ("I will also learn to use conditional logic using if statements.")
print ("\n")

#Task 3
print ("Task 3")
def BMI(height,weight):
    return (weight/height**2)*703

#Task 4
print ("Task 4")
userWeight = 0.0
userHeight = 0.0
userWeight = float(input("Please enter your Weight in pounds: "))
userHeight = float(input("Please enter your Height in inches: "))
userBMI = 0.0
userBMI = BMI(userHeight,userWeight)
print ("Your BMI is,",userBMI)
print ("\n")

#Task 5
def TheBMIVerdict(theBMIValue):
    if theBMIValue>=30:
        return "Your BMI suggests that you are obese."
    elif theBMIValue>=25:
        return "Your BMI suggests that you are overweight, but not quite obese."
    elif theBMIValue>=18.5:
        return "Your BMI suggests that your weight is in the normal range. You are neither overweight nor underweight."
    else:
        return "Your BMI suggests your weight is below normal for your height."

#Task 6
print ("Task 6")
Verdict = TheBMIVerdict(userBMI)
print (Verdict)