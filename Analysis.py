
import pandas as pd
import matplotlib.pyplot as plt


#----------------------------1. Loading the dataset-------------------------------
#Renaming the Dataset
csv_file = "Alzheimer's_Disease_and_Healthy_Aging_Data_20260511 (1).csv"

print("Loading the dataset.........")

df = pd.read_csv(csv_file)

print("Dataset Loaded")

print("Number of rows and columns in the full dataset: ", df.shape )

#---------------------2. Filter the Data to Arthritis Only----------------------

#Naming the Topic - Arthritis among older adults
arthritis = df[df["Topic"] == "Arthritis among older adults"].copy()

print("Number of arthritis rows before cleaning: ", len(arthritis))

#-----------------------------3. Cleaning the Data-----------------------------

#The data value column is the main percentage value
#convert it to a number so Python can calculate statistics with it
arthritis["Data_Value"] = pd.to_numeric(arthritis["Data_Value"], errors="coerce")

#Remove rows where Data_Value is missing
arthritis = arthritis.dropna(subset=["Data_Value"])

#Remove any duplicates
arthritis = arthritis.drop_duplicates()

#Rename Data_Value to Arthritis percentage
arthritis = arthritis.rename(columns={"Data_Value": "Arthritis_Percentage"})

print("Number of arthritis rows after cleaning", len(arthritis))

#--------------------4. Basic Statistics--------------------------------------

#Different important numbers
mean_value = arthritis["Arthritis_Percentage"].mean()
median_value = arthritis["Arthritis_Percentage"].median()
min_value = arthritis["Arthritis_Percentage"].min()
max_value = arthritis["Arthritis_Percentage"].max()
std_value = arthritis["Arthritis_Percentage"].std()

print("\nBasic statistics for arthritis percentage.")
print("Mean: ", round(mean_value, 2))
print("Median:", round(median_value, 2))
print("Minimum: ", round(min_value, 2))
print("Maximum: ", round(max_value, 2))
print("Standard Deviation: ", round(std_value, 2))


#-----------------Graph 1:Distribution of Arthritis Percentage-----------------------

plt.figure(figsize=(9,5))
plt.hist(arthritis["Arthritis_Percentage"], bins=20 , edgecolor="black")
plt.title("Distribution of Reported Arthritis Percentage")
plt.xlabel("Arthritis Percentage")
plt.ylabel("Number of Records")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()


#----------------------------Graph 2:Average By Age Group------------------------------

age_data = arthritis[arthritis["StratificationCategory1"] == "Age Group"]
age_average = age_data.groupby("Stratification1")["Arthritis_Percentage"].mean()
age_average = age_average.sort_values()

plt.figure(figsize=(9,5))
age_average.plot(kind="barh")
plt.title("Average Arthritis Percentage by Age Group")
plt.xlabel("Average Arthritis Percentage")
plt.ylabel("Age Group")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.show()


#----------------------------Graph 3:Average By Sex-----------------------------------

sex_data = arthritis[arthritis["StratificationCategory2"] == "Sex"]
sex_average = sex_data.groupby("Stratification2")["Arthritis_Percentage"].mean()
sex_average = sex_average.sort_values()

plt.figure(figsize=(8,5))
sex_average.plot(kind="bar")
plt.title("Average Arthritis Percentage by Sex")
plt.xlabel("Sex")
plt.ylabel("Average Arthritis Percentage")
plt.xticks(rotation=0)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()



#----------------------------Graph 4:Average By Race/Ethnicity-----------------------------------

race_data = arthritis[arthritis["StratificationCategory2"] == "Race/Ethnicity"]
race_average = race_data.groupby("Stratification2")["Arthritis_Percentage"].mean()
race_average = race_average.sort_values()

plt.figure(figsize=(10,6))
race_average.plot(kind="barh")
plt.title("Average Arthritis Percentage by Race/Ethnicity")
plt.xlabel("Average Arthritis Percentage")
plt.ylabel("Race/Ethnicity")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.show()



#-------------------------------------Graph 5:Top 10 Locations---------------------------------------

location_average = arthritis.groupby("LocationDesc")["Arthritis_Percentage"].mean()

#Remove National record if it appears, because we want states/locations.
location_average = location_average.drop(labels=["United States"], errors="ignore")

location_average = location_average.sort_values(ascending=False)
top_10_locations = location_average.head(10)


plt.figure(figsize=(10,6))
top_10_locations.sort_values().plot(kind="barh")
plt.title("Top 10 Locations by Average Arthritis Percentage")
plt.xlabel("Average Arthritis Percentage")
plt.ylabel("Location")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.show()

#-------------------------------------Graph 6:Bottom 10 Locations---------------------------------------

bottom_10_locations = location_average.tail(10)

plt.figure(figsize=(10,6))
bottom_10_locations.sort_values(ascending=False).plot(kind="barh")
plt.title("Bottom 10 Locations by Average Arthritis Percentage")
plt.xlabel("Average Arthritis Percentage")
plt.ylabel("Location")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.show()

#-------------------------------------Graph 7:Average Arthritis Percentage over time---------------------------------------

year_average = arthritis.groupby("YearStart")["Arthritis_Percentage"].mean()
year_average = year_average.sort_index()

plt.figure(figsize=(9, 5))
plt.plot(year_average.index, year_average.values, marker="o")
plt.title("Average Arthritis Percentage Over Time")
plt.xlabel("Year")
plt.ylabel("Average arthritis percentage")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

#-------------------------------------Graph 8:Comparison of Stratification Categories---------------------------------------

category_average = arthritis.groupby("StratificationCategory2")["Arthritis_Percentage"].mean()
category_average = category_average.sort_values()

plt.figure(figsize=(10, 5))
category_average.plot(kind="barh")
plt.title("Average Arthritis Percentage by Category Type")
plt.xlabel("Average arthritis percentage")
plt.ylabel("Category type")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.show()


#-------------------------------------Finish--------------------------------------

print("\n Finished!")
print("All graphs have been displayed.")
print("You can now copy them into your report.")
