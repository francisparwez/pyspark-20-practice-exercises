# 2. Select Specific Columns
# Using the DataFrame from Exercise 1:
# Tasks:
    # Select only name and city .
    # Select only name and age .
    # Display the results.
# Concepts:
    # select()

from pyspark.sql import SparkSession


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

# Select only name and city
print("Selected Columns (name and city):")
df.select("name", "city").show()

# Select only name and age
print("Selected Columns (name and age):")
df.select("name", "age").show()

# Stop SparkSession
spark.stop()
