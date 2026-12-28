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

spark = SparkSession.builder.appName("CustomersDataFrame").master("local[*]").getOrCreate()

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

spark.stop()