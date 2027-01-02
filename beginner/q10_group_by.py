# 10. Group By
# Use:
#     id employee department salary
#     1 Ali IT 60000
#     2 Sara HR 55000
#     3 Ahmed IT 70000
#     4 John Finance 80000
#     5 Maria HR 65000
#     6 David IT 75000
#     7 Emma Finance 90000
# Tasks:
#     Find:
#         1. Number of employees in each department.
#         2. Average salary by department.
#         3. Maximum salary by department.
#         4. Total salary by department.
#     Bonus: Sort departments by average salary from highest to lowest.
#     Concepts: groupBy() , agg()

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

# 1. Initialize SparkSession
spark = SparkSession.builder \
    .appName("DepartmentGroupBy") \
    .master("local[*]") \
    .getOrCreate()

# 2. Create the DataFrame
data = [
    (1, "Ali", "IT", 60000),
    (2, "Sara", "HR", 55000),
    (3, "Ahmed", "IT", 70000),
    (4, "John", "Finance", 80000),
    (5, "Maria", "HR", 65000),
    (6, "David", "IT", 75000),
    (7, "Emma", "Finance", 90000),
]
columns = ["id", "employee", "department", "salary"]

df = spark.createDataFrame(data, schema=columns)

# 3. Perform Group By, Aggregations, and Bonus Sorting
dept_summary = (
    df.groupBy("department")
    .agg(
        F.count("employee").alias("employee_count"),
        F.round(F.avg("salary"), 2).alias("avg_salary"),
        F.max("salary").alias("max_salary"),
        F.sum("salary").alias("total_salary"),
    )
    .orderBy(F.col("avg_salary").desc())
)

# 4. Display the result
dept_summary.show()

# 5. Stop the SparkSession
spark.stop()
