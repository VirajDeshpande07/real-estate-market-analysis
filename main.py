import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('data.csv')
df.drop_duplicates()
# Data Cleaning
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
print(df.columns.tolist())
#Numeric Columns Cleaning
# remove dollar signs from price column

df['price'] = df['price'].str.replace('$', '').str.replace(',', '').astype(float)
df['area'] = df['area'].astype(str).str.replace("," , "").astype(int)
df['rate_per_sqft'] = df['rate_per_sqft'].str.replace('$', '').str.replace(',', '').astype(float)
print(df['price'])
print(df['area'])
print(df['rate_per_sqft'])
# Categorical Columns Cleaning
df['status'] = df['status'].str.strip().str.lower()
df['rera_approval'] = df['rera_approval'].str.strip().str.lower().map({'approved by rera': True, 'not approved by rera': False}) 
print(df['rera_approval'])
df['flat_type'] = df['flat_type'].str.strip().str.lower()
df.drop_duplicates()
# print(df)
# print(df.info())

#Question 1: Which is the costliest flat in the dataset?

costliest_flat = df.loc[df['price'].idxmax()]
print(costliest_flat)

print(f"The costliest flat in the dataset is a {costliest_flat['bhk_count']}BHK {costliest_flat['flat_type']} located in {costliest_flat['locality']} with a price of {costliest_flat['price']/10000000} in crores {costliest_flat['socity']}.")

#Quesion 2 : Which locality has the highet average price?
averageprice_by_locality = df.groupby('locality')['price'].mean().idxmax()
print(f"The locality with the highest average price is {averageprice_by_locality}.")

#Question 3: Which locality has the highest rate per sqft?
highest_rate_locality = df.groupby('locality')['rate_per_sqft'].mean().idxmax()
print(f"The locality with the highest rate per sqft is {highest_rate_locality}.")

#Question 4: Do ready to move flats cost more than under construction flats?
ready_to_move_avg_price = df[df['status'] == 'ready to move']['price'].mean()
under_construction_avg_price=df[df['status'] == 'under construction']['price'].mean()
if ready_to_move_avg_price > under_construction_avg_price:
    print("Ready to move flats cost more than under construction flats.")
else:
    print("Under construction flats cost more than ready to move flats.")

#Quetion 5 : Do RERA-Approved flats command a price medium?
rera_approved_avg_price = df[df['rera_approval'] == True]['price'].mean()
rera_not_approved_avg_price = df[df['rera_approval'] == False]['price'].mean()
if rera_approved_avg_price > rera_not_approved_avg_price:
    print("RERA-approved flats command a price premium")
else:
    print("RERA-approved flats do not command a price premium")

#Question 6: How does area impact price?
# sns.scatterplot(data=df, x='area', y='price')
# plt.title('Area vs Price')
# plt.show()

#Question 7: Which BHK configuration is most expensive?
most_expensive_bhk = df.groupby('bhk_count')['price'].mean().idxmax()
print(f"The most expensive BHK configuration is {most_expensive_bhk} BHK.")

# Question 8 : Which is the most expensive property type?
most_expensive_property_type = df.groupby('flat_type')['rate_per_sqft'].mean().idxmax()
print(f"The most expensive property type is {most_expensive_property_type}")

#Question 9: Do certain builders or companies consistently price higher?
builder_avg_price = df.groupby('builder_name')['price'].mean().sort_values(ascending=False)
print("Average price by builder:")
print(builder_avg_price)

#Question 10 : Are larger homes always more expensive per square foot?
sns.scatterplot(data=df, x='area', y='rate_per_sqft')
plt.title('Area vs Rate per Sqft')
plt.show()
