import pandas as pd
import matplotlib.pyplot as plt

cd = pd.read_csv('College_data.csv')
print (cd)

mean_loan_default_rate = cd['loan_default_rate'].mean()
print (mean_loan_default_rate)
cd_filled_mean = cd.fillna('mean_load_default_rate')

plt.scatter(cd['tuition'], cd['sat_avg'])
plt.title('Tuition and SAT')
plt.xlabel('Tuition')
plt.ylabel('SAT Averages')
plt.show()

plt.scatter(cd['lon'], cd['lat'])
plt.title('Longitude and Latitude')
plt.xlabel('Longtitude')
plt.ylabel('Latitude')
plt.show()

plt.scatter(cd['sat_avg'], cd['loan_default_rate'])
plt.title('SAT and Loan Default Rate')
plt.xlabel('SAT Averages')
plt.ylabel('Loan Default Rates')
plt.show()

plt.scatter(cd['undergrads'], cd['sat_avg'])
plt.title('Undergraduates and SAT')
plt.xlabel('Undergraduates')
plt.ylabel('SAT Averages')
plt.show()

plt.scatter(cd['admission_rate'], cd['sat_avg'])
plt.title('Admission Rate and SAT')
plt.xlabel('Admission Rates')
plt.ylabel('SAT Averages')
plt.show()

plt.scatter(cd['admission_rate'], cd['tuition'])
plt.title('Admission Rate and Tuition')
plt.xlabel('Admissions Rates')
plt.ylabel('Tuition')
plt.show()

plt.hist(cd['lon'], bins = 25)
plt.title('Longitude Frequencies')
plt.xlabel('Longitude')
plt.ylabel('Frequencies')
plt.show()

plt.hist(cd['loan_default_rate'], bins = 25)
plt.title('Loan Default Rate Frequencies')
plt.xlabel('Loan Default Rates')
plt.ylabel('Frequencies')
plt.show()

plt.hist(cd['admission_rate'], bins = 25)
plt.title('Admission Rate Frequencies')
plt.xlabel('Admission Rates')
plt.ylabel('Frequencies')
plt.show()
