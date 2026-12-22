# 4. Create a New Column
# Use this data:
#     id name salary
#     1 Ali 50000
#     2 Sara 65000
#     3 Ahmed 45000
#     4 John 80000
#     5 Maria 70000
# Tasks:
#     Create a column called annual_salary .
# Calculate:
#     annual_salary = salary * 12
#     Display name , salary , and annual_salary .
# Concepts:
#     withColumn(),
#     column expressions

from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# 1. Initialize SparkSession
spark = SparkSession.builder.appName("CreateNewColumn").getOrCreate()

# 2. Create the DataFrame
data = [
    (1, "Ali", 50000),
    (2, "Sara", 65000),
    (3, "Ahmed", 45000),
    (4, "John", 80000),
    (5, "Maria", 70000),
]
columns = ["id", "name", "salary"]

df = spark.createDataFrame(data, schema=columns)

# 3. Create 'annual_salary' column using withColumn() and col() expression
df_updated = df.withColumn("annual_salary", col("salary") * 12)

# 4. Display name, salary, and annual_salary
df_updated.select("name", "salary", "annual_salary").show()