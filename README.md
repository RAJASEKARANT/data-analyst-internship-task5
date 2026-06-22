Exploratory Data Analysis (EDA)

 OUTPUT :
==================================================
FIRST 5 ROWS
==================================================
   Store        Date  Weekly_Sales  ...  Fuel_Price         CPI  Unemployment
0      1  05-02-2010    1643690.90  ...       2.572  211.096358         8.106
1      1  12-02-2010    1641957.44  ...       2.548  211.242170         8.106
2      1  19-02-2010    1611968.17  ...       2.514  211.289143         8.106
3      1  26-02-2010    1409727.59  ...       2.561  211.319643         8.106
4      1  05-03-2010    1554806.68  ...       2.625  211.350143         8.106

[5 rows x 8 columns]

Dataset Shape:
(6435, 8)

Column Names:
['Store', 'Date', 'Weekly_Sales', 'Holiday_Flag', 'Temperature', 'Fuel_Price', 'CPI', 'Unemployment']

Dataset Information:
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 6435 entries, 0 to 6434
Data columns (total 8 columns):
 #   Column        Non-Null Count  Dtype  
---  ------        --------------  -----  
 0   Store         6435 non-null   int64  
 1   Date          6435 non-null   object 
 2   Weekly_Sales  6435 non-null   float64
 3   Holiday_Flag  6435 non-null   int64  
 4   Temperature   6435 non-null   float64
 5   Fuel_Price    6435 non-null   float64
 6   CPI           6435 non-null   float64
 7   Unemployment  6435 non-null   float64
dtypes: float64(5), int64(2), object(1)
memory usage: 402.3+ KB

Statistical Summary:
             Store  Weekly_Sales  ...          CPI  Unemployment
count  6435.000000  6.435000e+03  ...  6435.000000   6435.000000
mean     23.000000  1.046965e+06  ...   171.578394      7.999151
std      12.988182  5.643666e+05  ...    39.356712      1.875885
min       1.000000  2.099862e+05  ...   126.064000      3.879000
25%      12.000000  5.533501e+05  ...   131.735000      6.891000
50%      23.000000  9.607460e+05  ...   182.616521      7.874000
75%      34.000000  1.420159e+06  ...   212.743293      8.622000
max      45.000000  3.818686e+06  ...   227.232807     14.313000

[8 rows x 7 columns]

Missing Values:
Store           0
Date            0
Weekly_Sales    0
Holiday_Flag    0
Temperature     0
Fuel_Price      0
CPI             0
Unemployment    0
dtype: int64

Duplicate Rows: 0

Holiday Flag Counts:
Holiday_Flag
0    5985
1     450
Name: count, dtype: int64
