












































































































































































































































































































































































































































































































































































































































































# cse103-lab-LAB4
## 1. FPL19: NumPy Array Analyzer

### Sample 1: Standard positive integers
*Input:*
text
6
10 20 30 40 50 60

*Output:*
text
Maximum: 60
Minimum: 10
Mean: 35.00
Elements at indices 1, 3, 5, ...: [20 40 60]
Array after adding 5: [15 25 35 45 55 65]


### Sample 2: Including negative numbers and zero
*Input:*
text
5
-10 0 5 -3 8

*Output:*
text
Maximum: 8
Minimum: -10
Mean: 0.00
Elements at indices 1, 3, 5, ...: [ 0 -3]
Array after adding 5: [-5  5 10  2 13]


### Sample 3: Decimal mean formatting check (n = 3)
*Input:*
text
3
4 7 2

*Output:*
text
Maximum: 7
Minimum: 2
Mean: 4.33
Elements at indices 1, 3, 5, ...: [7]
Array after adding 5: [ 9 12  7]
## 2. FPL20: Pandas Filtering and Sorting

### Sample 1: Eligible students with standard sorting
*Input:*
text
4
Aarav 85 90
Riya 55 80
Kabir 92 78
Neha 70 70

*Output:*
text
  name  marks  attendance
 Kabir     92          78
 Aarav     85          90
Total Eligible Count: 2


### Sample 2: Tied marks (sorted alphabetically by name)
*Input:*
text
4
Zoya 88 85
Ananya 88 92
Rohan 60 75
Dev 88 80

*Output:*
text
   name  marks  attendance
 Ananya     88          92
    Dev     88          80
   Zoya     88          85
  Rohan     60          75
Total Eligible Count: 4


### Sample 3: No eligible students
*Input:*
text
3
Meera 59 95
Arjun 80 74
Sana 45 60

*Output:*
text
No Eligible Students
FPL21: Missing-Value Cleaning and Group Summary

### Sample 1: Multiple categories with missing values (NA)
*Input:*
text
6
Electronics 200
Clothing 50
Electronics 300
Electronics NA
Clothing 70
Clothing NA

*Output:*
text
Missing Values Filled: 2
Category Averages:
Clothing: 60.00
Electronics: 250.00


### Sample 2: No missing values
*Input:*
text
4
Books 15
Toys 25
Books 25
Toys 35

*Output:*
text
Missing Values Filled: 0
Category Averages:
Books: 20.00
Toys: 30.00


### Sample 3: Decimal values and multiple missing entries in one group
*Input:*
text
5
Food 12.5
Food NA
Food 17.5
Drink 8.0
Drink NA

*Output:*
text
Missing Values Filled: 2
Category Averages:
Drink: 8.00
Food: 15.00
FPL22: Sales Visualization with Matplotlib and Seaborn

> *Note:* The submitted charts (sales_line.png and sales_bar.png) were generated using *Sample 1*.

### Sample 1: Monthly sales data (Used for submitted PNG charts)
*Input:*
text
4
Jan 1500.50
Feb 2300.00
Mar 1850.75
Apr 2750.25

*Output:*
text
Total Sales: 8401.50
Highest Sales: Apr (2750.25)


### Sample 2: Tied highest sales values (selects first record)
*Input:*
text
4
North 4200
South 5000
East 5000
West 3100

*Output:*
text
Total Sales: 17300.00
Highest Sales: South (5000.00)


### Sample 3: Sales with zero value included
*Input:*
text
3
Q1 0
Q2 1250.4
Q3 949.6

*Output:*
text
Total Sales: 2200.00
Highest Sales: Q2 (1250.40)
. FPL23: Student Performance Analytics

> *Note:* The submitted student_report.csv file was generated using *Sample 1*.

### Sample 1: Topper tie and attendance failure (Used for student_report.csv)
*Input:*
text
4
Aarav 80 90 85 92
Riya 90 85 80 88
Kabir 70 75 80 70
Neha 35 60 65 85

*Output:*
text
Class Average: 74.58
Highest Average: Aarav (85.00)
Students Passed: 2
Failed Students: Kabir, Neha


### Sample 2: All students pass (Failed Students: None)
*Input:*
text
3
Ananya 75 80 85 90
Dev 60 65 70 75
Zoya 92 95 98 96

*Output:*
text
Class Average: 81.11
Highest Average: Zoya (95.00)
Students Passed: 3
Failed Students: None


### Sample 3: Student fails solely due to low attendance (74 < 75)
*Input:*
text
3
Rohan 95 92 98 74
Meera 50 55 60 80
Sana 88 84 86 91

*Output:*
text
Class Average: 78.67
Highest Average: Rohan (95.00)
Students Passed: 2
Failed Students: Rohan
 FPL24: Sales Data Analysis and Category Report

> *Note:* The submitted category_report.csv and category_sales.png files were generated using *Sample 1*.

### Sample 1: Repeated product names across multiple records (Used for submitted CSV and PNG)
*Input:*
text
5
Laptop Electronics 1 800.00
Mouse Electronics 4 25.00
Laptop Electronics 1 200.00
Desk Furniture 3 250.00
Pen Stationery 20 5.00

*Output:*
text
Total Revenue: 1950.00
Highest Revenue Product: Laptop (1000.00)
Category Revenue:
Electronics: 1100.00
Furniture: 750.00
Stationery: 100.00


### Sample 2: Tied product revenues (selects alphabetically first product)
*Input:*
text
4
ZebraToy Toys 5 40.00
AppleWatch Gadgets 2 100.00
BookSet Books 4 25.00
AppleWatch Gadgets 0 50.00

*Output:*
text
Total Revenue: 500.00
Highest Revenue Product: AppleWatch (200.00)
Category Revenue:
Books: 100.00
Gadgets: 200.00
Toys: 200.00


### Sample 3: Single category and zero unit price record
*Input:*
text
3
Cable Accessories 3 15.50
Charger Accessories 2 30.00
Sticker Accessories 10 0.00

*Output:*
text
Total Revenue: 106.50
Highest Revenue Product: Charger (60.00)
Category Revenue:
Accessories: 106.50
