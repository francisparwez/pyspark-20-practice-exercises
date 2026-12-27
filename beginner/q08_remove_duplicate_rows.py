# 8. Remove Duplicate Rows
# Create:
#     id name city
#     1 Ali Karachi
#     2 Sara Lahore
#     3 Ahmed Islamabad
#     2 Sara Lahore
#     4 John Karachi
#     3 Ahmed Islamabad
# Tasks:
#     Find the number of rows before removing duplicates.
#     Remove duplicate rows.
#     Count the rows afterward.
#     Display the final DataFrame.
# Bonus:
#     Remove duplicates based only on name and city .
# Concepts:
#     dropDuplicates()
#     count()

from pyspark.sql import SparkSession

# 1. Initialize SparkSession
spark = SparkSession.builder.appName("RemoveDuplicateRows").getOrCreate()

data = [
    (1, "Ali", "Karachi"),
    (2, "Sara", "Lahore"),
    (3, "Ahmed", "Islamabad"),
    (2, "Sara", "Lahore"),
    (4, "John", "Karachi"),
    (3, "Ahmed", "Islamabad")
]

columns = ["id", "name", "city"]

df = spark.createDataFrame(data, columns)

# 2. Count the number of rows before removing duplicates
initial_count = df.count()

print(f"Initial row count: {initial_count}")

# 3. Remove duplicate rows
df_no_duplicates = df.dropDuplicates()

# 4. Count the number of rows after removing duplicates
final_count = df_no_duplicates.count()

print(f"Final row count after removing duplicates: {final_count}")

# 5. Display the final DataFrame
df_no_duplicates.show()

# 6. Bonus: Remove duplicates based only on name and city
df_no_duplicates_name_city = df.dropDuplicates(["name", "city"])

# 7. Count the number of rows after removing duplicates based on name and city
final_count_name_city = df_no_duplicates_name_city.count()

print(f"Final row count after removing duplicates based on name and city: {final_count_name_city}")
df_no_duplicates_name_city.show()

# 8. Stop the SparkSession
spark.stop()