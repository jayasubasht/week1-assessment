#!/usr/bin/env python
# coding: utf-8

# # Week 1 Data Analysis
# 
# This notebook explores employee data using Pandas and NumPy.

# In[3]:


import os
import pandas as pd
import numpy as np
from pathlib import Path

# Check current location
print("Current location:", os.getcwd())

# Load employee dataset
df = pd.read_csv("data/employees.csv")

# Display first 5 rows
print("Employee Dataset:")
display(df.head())


# In[4]:


# Dataset shape
print("Number of rows and columns:", df.shape)

# Column names
print("\nColumn Names:")
print(df.columns.tolist())

# Dataset information
print("\nDataset Information:")
df.info()

# Statistical summary
print("\nStatistical Summary:")
display(df.describe())


# In[5]:


# Department-wise employee count
print("Employee Count by Department:")
display(df["department"].value_counts())

# Average salary by department
print("\nAverage Salary by Department:")
display(df.groupby("department")["salary"].mean())

# Total salary by department
print("\nTotal Salary by Department:")
display(df.groupby("department")["salary"].sum())

# Employees from Chennai
print("\nEmployees from Chennai:")
display(df[df["city"] == "Chennai"])


# In[6]:


# Create NumPy array using employee salaries
salary_array = np.array(df["salary"])

print("Salary Array:")
print(salary_array)

print("\nMaximum Salary:", np.max(salary_array))
print("Minimum Salary:", np.min(salary_array))
print("Mean Salary:", np.mean(salary_array))
print("Total Salary:", np.sum(salary_array))

# Increase all salaries by 10%
new_salary = salary_array * 1.10

print("\nSalary after 10% increase:")
print(new_salary)


# In[7]:


# Measure execution time using %timeit
get_ipython().run_line_magic('timeit', 'df["salary"].mean()')

# Measure department-wise salary calculation
get_ipython().run_line_magic('timeit', 'df.groupby("department")["salary"].mean()')


# In[ ]:




