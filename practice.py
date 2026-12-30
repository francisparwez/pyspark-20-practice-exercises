# 1. Create Your First DataFrame
# Create a PySpark DataFrame using the following data:
#     id name age city
#     1 Ali 25 Karachi
#     2 Sara 28 Lahore
#     3 Ahmed 22 Islamabad
#     4 John 30 Karachi
#     5 Maria 27 Lahore
# Tasks:
#     Create the DataFrame.
#     Display all rows.
#     Display the schema.
#     Display the first 3 rows.
# Concepts:
#         SparkSession,
#         createDataFrame(),
#         show(),
#         printSchema()

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("PracticeSession").master("local[*]").getOrCreate()

data = [
    (1, "Ali", 25, "Karachi"),
    (2, "Sara", 28, "Lahore"),
    (3, "Ahmed", 22, "Islamabad"),
    (4, "John", 30, "Karachi"),
    (5, "Maria", 27, "Lahore"),
]

columns = ["id", "name", "age", "city"]

df = spark.createDataFrame(data, schema=columns)

print("All Rows")
df.show()

print("DataFrame Schema:")
df.printSchema()

print("First 3 Rows:")
df.show(n=3)

# 2. Select Specific Columns
# Using the DataFrame from Exercise 1:
# Tasks:
    # Select only name and city .
    # Select only name and age .
    # Display the results.
# Concepts:
    # select()

# Select only name and city
print("Selected Columns (name and city):")
df.select("name", "city").show()

# Select only name and age
print("Selected Columns (name and age):")
df.select("name", "age").show()

spark.stop()