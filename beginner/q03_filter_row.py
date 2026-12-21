# 3. Filter Rows
# Using the same DataFrame:
#     Tasks:
#         1. Find people older than 25.
#         2. Find people who live in Karachi.
#         3. Find people younger than or equal to 25.
#         4. Find people who live in Lahore and are older than 25.
# Concepts:   
#     filter()
#     where()
#     comparison operators
#     &

from pyspark.sql import SparkSession
from pyspark.sql.functions import col


# Initialize SparkSession
spark = SparkSession.builder \
    .appName("CustomersDataFrame") \
    .master("local[*]") \
    .getOrCreate()

# Create sample data
data = [
    (1, "Ali", 25, "Karachi"),
    (2, "Sara", 28, "Lahore"),
    (3, "Ahmed", 22, "Islamabad"),
    (4, "John", 30, "Karachi"),
    (5, "Maria", 27, "Lahore"),
]

columns = ["id", "name", "age", "city"]

# Create DataFrame
df = spark.createDataFrame(data, schema=columns)

# 1. Find people older than 25
print("1. People older than 25:")
df.filter(col("age") > 25).show()

# 2. Find people who live in Karachi
print("2. People who live in Karachi:")
df.filter(col("city") == "Karachi").show()

# 3. Find people younger than or equal to 25
print("3. People younger than or equal to 25:")
df.filter(col("age") <= 25).show()

# 4. Find people who live in Lahore and are older than 25
print("4. People who live in Lahore and are older than 25:")
df.filter((col("city") == "Lahore") & (col("age") > 25)).show()