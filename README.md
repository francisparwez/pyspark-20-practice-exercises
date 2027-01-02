# 🚀 20 PySpark Practice Exercises

A structured collection of **20 hands-on PySpark practice exercises**, designed to develop practical skills in distributed data processing, DataFrame manipulation, data cleaning, aggregation, joins, and window functions.

The exercises are divided into two difficulty levels, progressing from fundamental PySpark operations to intermediate data analytics and data engineering challenges.

## 🎯 Project Objectives

- Develop a strong understanding of PySpark and its DataFrame API.
- Learn to manipulate, transform, and analyse distributed datasets.
- Practise data cleaning and preprocessing techniques.
- Perform aggregations and grouping operations.
- Understand and implement different types of DataFrame joins.
- Develop practical experience with PySpark window functions.
- Apply PySpark concepts to real-world data analytics scenarios.

## 📚 Exercise Structure

This repository contains **20 exercises**, divided into two levels.

### 🟢 Beginner Level (Q1–Q10)

Focus: PySpark fundamentals and basic DataFrame operations.

| #   | Exercise                    | Key Concepts                                           |
| --- | --------------------------- | ------------------------------------------------------ |
| 01  | Create Your First DataFrame | SparkSession, createDataFrame(), show(), printSchema() |
| 02  | Select Specific Columns     | select()                                               |
| 03  | Filter Rows                 | filter(), where(), comparison operators                |
| 04  | Create a New Column         | withColumn(), column expressions                       |
| 05  | Rename and Drop Columns     | withColumnRenamed(), drop()                            |
| 06  | Sort a DataFrame            | orderBy(), asc(), desc()                               |
| 07  | Handle Missing Values       | isNull(), isNotNull(), dropna(), fillna()              |
| 08  | Remove Duplicate Rows       | dropDuplicates(), count()                              |
| 09  | Calculate Basic Statistics  | agg(), sum(), avg(), min(), max(), count()             |
| 10  | Group By                    | groupBy(), agg()                                       |

### 🟠 Intermediate Level (Q11–Q20)

Focus: Advanced DataFrame transformations, aggregations, joins, and analytical operations.

| #   | Exercise                                | Key Concepts                                                                       |
| --- | --------------------------------------- | ---------------------------------------------------------------------------------- |
| 11  | Conditional Columns with when()         | when(), otherwise()                                                                |
| 12  | Multiple Aggregations                   | groupBy(), multiple aggregations, aliases                                          |
| 13  | Group By + HAVING Equivalent            | groupBy(), agg(), filter()                                                         |
| 14  | Join Two DataFrames                     | join(), inner join, left join                                                      |
| 15  | Find Top N Employees Per Department     | Window functions, partitionBy(), orderBy(), row_number()                           |
| 16  | Rank Employees Within Departments       | rank(), dense_rank(), window functions                                             |
| 17  | Running Total                           | Window functions, cumulative sum()                                                 |
| 18  | Compare Current Row With Previous Row   | lag(), window functions                                                            |
| 19  | Customer Purchase Analysis              | Aggregations, window functions                                                     |
| 20  | Mini PySpark Data Engineering Challenge | Data cleaning, feature engineering, aggregations, joins, ranking, window functions |

## 🛠️ Technologies & Tools

- **Programming Language:** Python
- **Big Data Framework:** Apache Spark
- **Python API:** PySpark
- **Development Environment:** Visual Studio Code (Python scripts)
- **Version Control:** Git & GitHub

## 📖 Learning Roadmap

The exercises follow a progressive learning path:

1. **DataFrame Fundamentals** – Creating, inspecting, and manipulating DataFrames.
2. **Data Transformation** – Selecting, filtering, sorting, and creating columns.
3. **Data Cleaning** – Handling missing values and removing duplicates.
4. **Aggregations** – Applying aggregate functions and grouping datasets.
5. **Joins** – Combining multiple DataFrames.
6. **Window Functions** – Implementing row_number(), rank(), dense_rank(), and lag().
7. **Real-World Analysis** – Performing customer, sales, and product analysis.
8. **Data Engineering Challenge** – Building an end-to-end PySpark analysis pipeline.

## ⚙️ Getting Started

### Prerequisites

- Python installed.
- Java installed and configured for Apache Spark.
- Basic understanding of Python programming.
- Familiarity with Pandas and DataFrame operations is helpful.

### Installation

Install PySpark using pip:

```bash
pip install pyspark
```

### Verify Installation

```python
import pyspark

print(pyspark.__version__)
```

### Initialize SparkSession

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("PySpark Practice Exercises") \
    .master("local[*]") \
    .getOrCreate()
```

## 📂 Repository Structure

```text
pyspark-20-practice-exercises/
├── beginner
│   ├── q01_create_first_dataframe.py
│   ├── q02_select_specific_columns.py
│   ├── q03_filter_row.py
│   ├── q04_create_a_new_column.py
│   ├── q05_rename__drop_columns.py
│   ├── q06_sort_a_dataframe.py
│   ├── q07_handle_missing_values.py
│   ├── q08_remove_duplicate_rows.py
│   ├── q09_calculate_basic_statistics.py
│   └── q10_group_by.py
├── practice.py
└── README.md
```

## 📈 Progress Tracker

### Beginner Level

- [x] Q01 – Create Your First DataFrame
- [x] Q02 – Select Specific Columns
- [x] Q03 – Filter Rows
- [x] Q04 – Create a New Column
- [x] Q05 – Rename and Drop Columns
- [x] Q06 – Sort a DataFrame
- [x] Q07 – Handle Missing Values
- [x] Q08 – Remove Duplicate Rows
- [x] Q09 – Calculate Basic Statistics
- [x] Q10 – Group By

### Intermediate Level

- [ ] Q11 – Conditional Columns with when()
- [ ] Q12 – Multiple Aggregations
- [ ] Q13 – Group By + HAVING Equivalent
- [ ] Q14 – Join Two DataFrames
- [ ] Q15 – Find Top N Employees Per Department
- [ ] Q16 – Rank Employees Within Departments
- [ ] Q17 – Running Total
- [ ] Q18 – Compare Current Row With Previous Row
- [ ] Q19 – Customer Purchase Analysis
- [ ] Q20 – Mini PySpark Data Engineering Challenge

### Completed Exercise Details

#### Q01 – Create Your First DataFrame

**Objective:** Practise creating a PySpark DataFrame, inspecting its structure, displaying all records, and retrieving the first three rows.

**Implementation:**

- Initialized a SparkSession named `PracticeSession` using `local[*]` for local execution.
- Created a dataset containing five customer records with `id`, `name`, `age`, and `city` fields.
- Defined the column names using a list and created the DataFrame with `createDataFrame()`.
- Used `show()` to display all records.
- Used `printSchema()` to inspect the DataFrame schema and inferred column data types.
- Used `show(n=3)` to display the first three records.
- Reused this DataFrame for Q02 in the same practice script.

**Key Functions:** `SparkSession.builder`, `createDataFrame()`, `show()`, `printSchema()`

#### Q02 – Select Specific Columns

**Objective:** Practise selecting and displaying specific columns from the customer DataFrame created in Q01.

**Implementation:**

- Reused the DataFrame created in Q01 within the same `PracticeSession` SparkSession.
- Used `select("name", "city")` to display only the customer names and cities.
- Used `select("name", "age")` to display only the customer names and ages.
- Displayed both selected DataFrames using `show()`.
- Stopped the SparkSession using `spark.stop()` after completing both exercises.

**Key Functions:** `select()`, `show()`, `stop()`

#### Q03 – Filter Rows

**Objective:** Filter the customer DataFrame to retrieve records that satisfy specific age and city conditions.

**Implementation:**

- Initialized a SparkSession named `CustomersDataFrame` using `local[*]` for local execution.
- Created a DataFrame containing the same five customer records with `id`, `name`, `age`, and `city` fields.
- Imported `col` from `pyspark.sql.functions` to reference DataFrame columns in filter conditions.
- Used `filter(col("age") > 25)` to find people older than 25.
- Used `filter(col("city") == "Karachi")` to find people who live in Karachi.
- Used `filter(col("age") <= 25)` to find people aged 25 or younger.
- Combined two conditions with the `&` operator inside `filter()` to find people who live in Lahore and are older than 25.
- Displayed each filtered result using `show()`.
- Stopped the SparkSession using `spark.stop()` after completing the operations.

**Key Functions:** `SparkSession.builder`, `createDataFrame()`, `col()`, `filter()`, comparison operators (`>`, `==`, `<=`), `&`, `show()`, `stop()`

#### Q04 – Create a New Column

**Objective:** Create an `annual_salary` column by multiplying each employee's monthly salary by 12, then display the employee name, monthly salary, and annual salary.

**Implementation:**

- Initialized a SparkSession with the application name `CreateNewColumn`.
- Created a DataFrame containing five records with `id`, `name`, and `salary` fields.
- Imported `col` from `pyspark.sql.functions` to reference the salary column in an expression.
- Used `withColumn("annual_salary", col("salary") * 12)` to add the annual salary column.
- Used `select("name", "salary", "annual_salary")` to display only the requested columns.
- Displayed the selected columns using `show()`.

**Key Functions:** `SparkSession.builder`, `createDataFrame()`, `col()`, `withColumn()`, column expressions, `select()`, `show()`

#### Q05 – Rename and Drop Columns

**Objective:** Rename the `salary` column to `monthly_salary`, create an `annual_salary` column by multiplying the monthly salary by 12, remove the original `id` column, and display the final DataFrame.

**Implementation:**

- Initialized a SparkSession with the application name `RenameDropColumns`.
- Created a DataFrame containing five records with `id`, `name`, and `salary` fields.
- Used `withColumnRenamed("salary", "monthly_salary")` to rename the salary column.
- Used `withColumn()` with `col("monthly_salary") * 12` to create the `annual_salary` column.
- Used `drop("id")` to remove the original ID column.
- Displayed the final DataFrame using `show()`.
- Stopped the SparkSession using `spark.stop()` after completing the operations.

**Key Functions:** `SparkSession.builder`, `createDataFrame()`, `withColumnRenamed()`, `withColumn()`, `col()`, `drop()`, `show()`, `stop()`

#### Q06 – Sort a DataFrame

**Objective:** Sort the employee DataFrame by salary in ascending order, by salary in descending order, and by salary in descending order followed by employee name in ascending order.

**Implementation:**

- Initialized a SparkSession with the application name `SortDataFrame`.
- Created a DataFrame containing five employee records with `id`, `name`, and `salary` fields.
- Used `orderBy(col("salary").asc())` to sort employees from the lowest to the highest salary.
- Used `orderBy(col("salary").desc())` to sort employees from the highest to the lowest salary.
- Used `orderBy(col("salary").desc(), col("name").asc())` to sort by salary descending and then name ascending.
- Displayed each sorted DataFrame using `show()`.
- Stopped the SparkSession using `spark.stop()` after completing the operations.

**Key Functions:** `SparkSession.builder`, `createDataFrame()`, `col()`, `orderBy()`, `asc()`, `desc()`, `show()`, `stop()`

#### Q07 – Handle Missing Values

**Objective:** Identify the number of missing values in each DataFrame column, remove rows containing missing values, and replace missing `age` and `salary` values with `0`.

**Implementation:**

- Initialized a SparkSession with the application name `HandleMissingValues`.
- Created a DataFrame containing five records with `id`, `name`, `age`, and `salary` fields, including missing values represented by `None`.
- Imported `col` and `sum` from `pyspark.sql.functions` to count missing values in each column.
- Used `col(c).isNull().cast("int")` with `sum()` to calculate the number of missing values for every column.
- Used `dropna()` to remove rows containing missing values and displayed the resulting DataFrame.
- Used `fillna({"age": 0, "salary": 0})` to replace missing age and salary values with `0` in a single DataFrame.
- Displayed the missing-value counts, the DataFrame without missing rows, and the filled DataFrame using `show()`.
- Stopped the SparkSession using `spark.stop()` after completing the operations.

**Key Functions:** `SparkSession.builder`, `createDataFrame()`, `col()`, `isNull()`, `cast()`, `sum()`, `dropna()`, `fillna()`, `show()`, `stop()`

#### Q08 – Remove Duplicate Rows

**Objective:** Count the rows in the DataFrame before and after removing duplicate records, display the deduplicated DataFrame, and remove duplicates based only on `name` and `city` as a bonus task.

**Implementation:**

- Initialized a SparkSession with the application name `RemoveDuplicateRows`.
- Created a DataFrame containing six records with `id`, `name`, and `city` fields, including two repeated records.
- Used `count()` to determine the number of rows before removing duplicates.
- Used `dropDuplicates()` to remove rows with identical values across all columns.
- Used `count()` again to determine the number of rows after removing duplicates.
- Displayed the deduplicated DataFrame using `show()`.
- As a bonus, used `dropDuplicates(["name", "city"])` to remove duplicates based only on the `name` and `city` columns.
- Counted and displayed the resulting DataFrame after the bonus deduplication.
- Stopped the SparkSession using `spark.stop()` after completing the operations.

**Key Functions:** `SparkSession.builder`, `createDataFrame()`, `count()`, `dropDuplicates()`, `show()`, `stop()`

#### Q09 – Calculate Basic Statistics

**Objective:** Calculate the total, average, minimum, and maximum employee salaries, along with the number of employees in the DataFrame.

**Implementation:**

- Initialized a SparkSession named `BasicStatistics` using `local[*]` for local execution.
- Created a DataFrame containing five employee records with `id`, `employee`, and `salary` fields.
- Imported `avg`, `count`, `max`, `min`, and `sum` from `pyspark.sql.functions`.
- Used `agg()` to calculate all five statistics in a single aggregation.
- Used `sum("salary")` to calculate the total salary and `avg("salary")` to calculate the average salary.
- Used `min("salary")` and `max("salary")` to find the minimum and maximum salaries.
- Used `count("id")` to calculate the number of employees.
- Assigned descriptive output names using `alias()` and displayed the results using `show()`.
- Stopped the SparkSession using `spark.stop()` after completing the operations.

**Key Functions:** `SparkSession.builder`, `createDataFrame()`, `agg()`, `sum()`, `avg()`, `min()`, `max()`, `count()`, `alias()`, `show()`, `stop()`

#### Q10 – Group By

**Objective:** Group employees by department and calculate the employee count, average salary, maximum salary, and total salary for each department. Sort the results by average salary from highest to lowest as a bonus task.

**Implementation:**

- Initialized a SparkSession named `DepartmentGroupBy` using `local[*]` for local execution.
- Created a DataFrame containing seven employee records with `id`, `employee`, `department`, and `salary` fields.
- Imported PySpark SQL functions using the `functions` alias `F`.
- Used `groupBy("department")` to group employees by department.
- Used `agg()` to calculate the employee count, average salary, maximum salary, and total salary for each department.
- Used `F.round(..., 2)` to round average salaries to two decimal places and `alias()` to assign descriptive column names.
- As a bonus, used `orderBy(F.col("avg_salary").desc())` to sort departments by average salary from highest to lowest.
- Displayed the department summary using `show()`.
- Stopped the SparkSession using `spark.stop()` after completing the operations.

**Key Functions:** `SparkSession.builder`, `createDataFrame()`, `groupBy()`, `agg()`, `count()`, `avg()`, `round()`, `max()`, `sum()`, `alias()`, `orderBy()`, `col()`, `desc()`, `show()`, `stop()`

## 🎯 Learning Approach

Each exercise is designed to reinforce practical PySpark concepts through hands-on implementation.

The approach is to:

- Attempt each exercise independently before referring to solutions.
- Understand the logic behind each transformation.
- Experiment with different PySpark functions.
- Validate results and investigate unexpected outputs.
- Progress from basic operations to more complex analytical problems.

**The ultimate goal is to develop practical PySpark skills and build a strong foundation for working with big data and data engineering workflows.**

---

⭐ _Learning by doing, one exercise at a time._
