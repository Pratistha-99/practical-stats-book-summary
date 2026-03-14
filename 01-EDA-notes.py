import numpy as np
from scipy import stats
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#===================================================================

# # MEASURE OF CENTRAL TENDENCY / ESTIMATE OF LOCATION
# data = np.array([1,10,16,19,22,25,28,33,78,100])
# weights = np.array([10,5,3,4,7,6,2,8,1,9])
# print(data)

# print(np.mean(data)) # mean
# print(stats.trim_mean(data,0.2)) # trimmed mean with removal of 20% lowest & highest
# print(np.median(data)) # median
# print(np.average(data,weights=weights)) # weighted mean

#===================================================================

# #ESTIMATE OF VARIANCE
'''
If data is:
Normal → use Standard Deviation
Skewed / Outliers → use IQR or Percentiles
Need interpretability → use MAD
Mathematical modeling → use Variance
Quick extreme spread → use Range
'''
# data = [12, 15, 18, 21, 24, 30, 100]

# # Range
# range_value = max(data)-min(data)
# print(range_value)

# # Variance (Population vs Sample)
# variance_value = np.var(data) # Population Variance
# print(variance_value)

# variance_value = np.var(data,ddof=1) # Sample Variance with delta degree of freedom
# print(variance_value)

# # Standard Deviation (Population vs Sample)
# print(np.std(data)) # Population SD
# print(np.std(data,ddof=1)) # Sample SD

# # Mean Absolute Deviation (MAD)
# print(np.mean(np.abs(data-(np.mean(data))))) # Take mean of absolute diff of data and the mean

# # Percentile - uses percentage scale 0-100
# print(np.percentile(data,[10,20,30,40,50]))
# # Quantile - use decimal from 0-1 or a probabilistic scale
# print(np.quantile(data,[0.1,0.2,0.3,0.4,0.5]))

# # Interquartile Range(Q3-Q1)
# q1 = np.percentile(data,25) # Gets the 25th percentile
# q3 = np.percentile(data,75) # Gets the 75th percentile
# iqr = q3-q1 # Calculating the IQR
# print(iqr)

# # Percentile() becomes .quantile in pandas. There is no specific percentile func in pandas
# print(np.percentile(data,70)) # 70th percentile in numpy
# data_p = pd.Series(data) # Converting data into series for pandas
# print(data_p.quantile(0.70)) #0.7 quantile in pandas

#===================================================================

# # EXPLORING DATA DISTRIBUTION
'''
1. Percentiles & Boxplot
2. Frequency Tables & Histogram
3. Density Estimates
'''

# # Generated random data
# np.random.seed(42) # Randomly generates same random data every run
# population = np.random.randint(500_000, 10_000_000, 50)

# #Percentiles
# print(np.percentile(population,[5,25,50,75,95]))
# The median number is 4888521.5, 5th percentile is 679171.45 and the 95th percentile is 9113438.3 which is a high variability

# #Boxplot
# plt.boxplot(population)
# plt.title("Boxplot of Population")
# plt.show()

# #Frequency Tab;e
'''pd.cut() → Equal WIDTH bins
This splits the range of data into equal-sized intervals.
Important:
Bin size (width) is same 
Number of observations in each bin can be different
----------------------------
When to use cut()
When actual value ranges matter
Histogram-like grouping
Business thresholds
'''
# print(pd.cut(population, bins=5).value_counts()) # create 5 equal width bins

'''
pd.qcut() → Equal FREQUENCY bins ⭐
This splits data so that:
Each bin has same number of observations
Bin widths will NOT be equal.
----------------------------
When to use qcut()
Ranking
Customer segmentation
Risk scoring
Percentile analysis
'''
# print(pd.qcut(population, q=5).value_counts()) 

# # Histogram(Visual Frequency)
# plt.hist(population,bins=10)# Histogram of 10 bin sizes
# plt.title('Histogram of Population')
# plt.xlabel('Value')
# plt.ylabel('Frequency')
# plt.show() # Show histogram

# # Density Estimate aka Kernel Density Estimate (KDE)
# sns.kdeplot(population)
# plt.title('Density Estimate of Population')
# plt.show()

# # Creating a Histogram with Density Estimate
# sns.histplot(population,bins=10,kde=True)
# plt.title('Histogram with Density Estimate')
# plt.xlabel('Value')
# plt.ylabel('Frequency')
# plt.show()
'''SIMPLE WAY TO READ ANY Histogram + KDE

Always ask:

1️⃣ Where are most bars tall? → center
2️⃣ Where is curve highest? → mode
3️⃣ How wide is data? → spread
4️⃣ Which side has longer tail? → skew
5️⃣ How many peaks? → modality

The histogram and density estimate show that most population values
lie between approximately 3M and 7M, with a peak concentration around
5M–6M. The distribution appears slightly right-skewed with a 
wide spread ranging roughly from 0.5M to 10M.
'''

#===================================================================

# # EXPLORING BINARY & CATEGORICAL DATA

# # Bar Chart
# Histogram → numeric continuous data distribution
# Bar plot → categorical data comparison

# dept = ["CS", "Math", "Physics"]
# count = [50, 30, 20]

# plt.bar(dept,count, color=["pink", "lightcoral", "skyblue"])
# plt.xlabel('Department',fontsize=12,fontweight="bold",color='darkgreen')
# plt.ylabel('Size',fontsize=12,fontweight="bold",color='gray')
# plt.tick_params(axis='both',labelsize=8)
# plt.show()

# # Using .plot() method as Pandas has built-in plotting wrappers around Matplotlib.
# df = pd.DataFrame({
#     "dept": ["CS", "Math", "Physics"],
#     "sales": [50,80,35]
# })
# print(df)
# df.plot.bar(x='dept',y='sales',color=["pink", "lightcoral", "skyblue"])
# plt.xlabel('Department',fontsize=12,fontweight="bold",color='darkgreen')
# plt.ylabel('Size',fontsize=12,fontweight="bold",color='gray')
# plt.tick_params(axis='both',labelsize=8)
# plt.show()

# # Expected Value - when weight(probabilities) exist
# category = np.array([0,5,10])
# probs = np.array([0.2,0.5,0.3])

# # 3 diff ways of calculating expected value
# expected_mean = np.sum(category * probs)
# em = np.dot(probs,category)
# em_avg = np.average(category,weights=probs)

# print(expected_mean,em,em_avg)


#===================================================================

# # CORRELATION
# exam_cor = pd.DataFrame({
#     "hours": [1,2,3,4,5],
#     "marks": [40,50,60,70,80]
# })
# # Correlation Coefficient
# # print(exam_cor['hours'].corr(exam_cor['marks'])) # +1 correlation shows positive relation

# exam_cor = pd.DataFrame({
#     "hours": [1,2,3,4,5],
#     "marks": [40,50,60,70,80],
#     'sleep': [8,7,5,6,4]
# })
# # Correlation Matrix
# # print(exam_cor.corr()) # shows relationship between every pair
# # Diagnoal is always 1 and upper/lower cell shows relation

# # Visualising correlation matrix
# sns.heatmap(exam_cor.corr(),annot=True)
# plt.show()


'''Covariance - Whether two variables move together or opposite. Range: –∞ to +∞
If one increases and the other increases → positive covariance
If one increases and the other decreases → negative covariance
Covariance is hard to interpret bc it depends upon the scale (units) of variables.
If you change the unit → covariance value changes. Even though the relationship between variables stays the same.
Corelation is a standardized covariace and removes unit effect. 
'''
# hours = [1,2,3,4,5]
# marks = [40,50,60,70,80]

# print(np.cov(hours, marks)) # Covariance matrix
# print(np.corrcoef(hours,marks))

''' LEARNING NOTES
| Feature           | `np.corrcoef()`    | `.corr()`                |
| ----------------- | ------------------ | ------------------------ |
| Library           | NumPy              | Pandas                   |
| Data type         | arrays             | DataFrames / Series      |
| Output            | matrix (no labels) | labeled table            |
| Ease of use       | lower              | higher                   |
| Methods supported | Pearson only       | Pearson/Spearman/Kendall |
'''

# # Visualizing relationship with Scatter plot
# plt.scatter(hours,marks)
# plt.title('Relation b/w hours studied and marks obtained',fontsize = 12)
# plt.xlabel('Hours Studied',fontsize = 10)
# plt.ylabel('Marks',fontsize = 10)
# plt.tick_params(axis='both')
# plt.show()

#===================================================================

# Exploring Two or More Variables
'''
Univariate Analysis - Analysis of one variable at a time
Bivariate Analysis - Analysis of two variables together
Multivariate Analysis - Analysis of more than two variables at a time
'''
# # 1. Two Numerical Variables: Hexagonal Binning & Contour plots
# x = np.random.randn(10000)
# y = np.random.randn(10000)

# # Hexagon binning - scatter plot is effective in small dataset only
# # We use hexbin for large 2D data adn for density viualisation (shows how crowded the data points are in a region). Its good for relationship exploration.
# plt.hexbin(x,y,gridsize=25,cmap='Blues') #gridsize controls number of hexagons. Small->big hexagon, large->small hexagon
# plt.colorbar(label='count')
# plt.show()

# # Contour Plots
# '''
# Helps in understanding of smooth density, clusters, prob like visualization
# '''
# x = np.random.randn(1000)
# y = np.random.randn(1000)
# sns.kdeplot(x=x, y=y, fill=True) # Dark area represents highly densed area, light area means low density. Since its a Normal distribution, everything looks aligned and data is dense in center and less dense in outer range
# plt.show()

# x = np.random.rand(1000)
# y = np.random.rand(1000)
# sns.kdeplot(x=x, y=y, fill=True) 
# plt.show()


# # 2. Two Categorical Variables: Contingency Table
# # Categorical vs categorical - Contingency table: shows how diff categories are related. a table of counts/frequncies of category combination
# # Used in chi-square test (categorical vs categorical)

# df = pd.DataFrame({
#     "Gender": ["Male","Male","Female","Female"],
#     "Drink": ["Tea","Coffee","Tea","Tea"]
# })
# #Contingency table for gender and drink variable. Normalize will convert count to row percentage
# #print(pd.crosstab(df['Gender'],df['Drink'],normalize='index')) # Index normalizes rows, columns normalize columns, all normalize entire table

# # Visualising the contingency table
# sns.heatmap(pd.crosstab(df['Gender'],df['Drink'],normalize='index'),annot=True)
# plt.show()


# 3. Numerical Variable and a Categorical Variable: Boxplots & Violin Plots

# data = [12,15,18,21,24,30,100]
# # plt.boxplot(data) # Box plot representation for the data
# # Vionlin Plot - Density estimation for the boxplot. Width represents concentration of datapoints
# # Wide: Many Values, Narrow: Few Values
# plt.violinplot(data, showmeans=True, showmedians=True) # Vionlin plot with mean and median marking
# plt.scatter(1, (np.mean(data)), color="red", s=80) #in the first vionlin, put the mean mark as red color 
# plt.scatter(1,(np.median(data)), color="blue", s=80) # Mark the median of violet 1 with blue color
# plt.show()


'''
| Relation      | Likely Shape                       |
| ------------- | ---------------------------------- |
| Mean > Median | Right skew                         |
| Mean < Median | Left skew                          |
| Mean ≈ Median | Symmetric (not necessarily normal) |
'''