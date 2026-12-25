# 6. Sort a DataFrame
# Using the salary DataFrame:
#     Tasks:
#         1. Sort employees by salary from lowest to highest.
#         2. Sort employees by salary from highest to lowest.
#         3. Sort by salary descending and then name ascending.
#     Concepts:
#         orderBy()
#         asc()
#         desc()

from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# 1. Initialize SparkSession
spark = SparkSession.builder.appName("SortDataFrame").getOrCreate()

# 2. Create the DataFrame
data = [
    (1, "Ali", 50000),
    (2, "Sara", 65000),
    (3, "Ahmed", 45000),
    (4, "John", 80000),
    (5, "Maria", 70000),
]

# Define the schema
columns = ["id", "name", "salary"]

# Create the DataFrame
df = spark.createDataFrame(data, schema=columns)

# 3. Sort employees by salary from lowest to highest
df_sorted_asc = df.orderBy(col("salary").asc())

# 4. Sort employees by salary from highest to lowest
df_sorted_desc = df.orderBy(col("salary").desc())

# 5. Sort by salary descending and then name ascending
df_sorted_multi = df.orderBy(col("salary").desc(), col("name").asc())

# 6. Display the sorted DataFrames
print("Sorted by salary (ascending):")  
df_sorted_asc.show()

print("Sorted by salary (descending):")
df_sorted_desc.show()

print("Sorted by salary (descending) and then name (ascending):")
df_sorted_multi.show()

# 7. Stop the SparkSession
spark.stop()