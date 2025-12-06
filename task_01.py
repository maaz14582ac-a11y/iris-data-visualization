#!/usr/bin/env python
# coding: utf-8

# # Task:01

# In[1]:


get_ipython().system('pip install pandas matplotlib seaborn')


# In[2]:


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# In[10]:


df = sns.load_dataset("iris")


# In[9]:


print(type(df))


# 1. Dataset Shape (Rows, Columns)

# In[12]:


df.shape


# 2. Column Name

# In[13]:


df.columns


# 3. First 5 Rows
# 

# In[14]:


df.head


# 4: Basic Data Summary

# In[15]:


df.describe()


# 5: Scatter Plot (Relationship Between Variables)

# In[16]:


plt.figure()
sns.scatterplot(data=df, x="sepal_length",y="sepal_width", hue="species")
plt.title("Sepal Length vs Sepal Width")
plt.show()


# 6: Histogram (Distribution of a Feature)

# In[20]:


plt.figure()
plt.hist(df["petal_length"], bins=20)
plt.title("Distribution of Petal Length")
plt.xlabel("Petal Length")
plt.ylabel("Frequency")
plt.show()


# Box plot to detect outliers and spread of values.

# In[22]:


plt.figure()
sns.boxplot(x=df["petal_length"])
plt.title("Box Plot of Petal Width")
plt.show()


# In[ ]:




