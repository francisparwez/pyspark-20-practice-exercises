# 9. Calculate Basic Statistics
# Use:
# id employee salary
# 1 Ali 50000
# 2 Sara 65000
# 3 Ahmed 45000
# 4 John 80000
# 5 Maria 70000
# Tasks:
# Calculate:
# Total salary
# Average salary
# Minimum salary
# Maximum salary
# Number of employees
# Concepts: agg() , sum() , avg() , min() , max() , count()

from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, count, max, min, sum

# Initialize Spark session
spark = SparkSession.builder \
    .appName("BasicStatistics") \
    .master("local[*]") \
    .getOrCreate()

# Create DataFrame
data = [
    (1, "Ali", 50000),
    (2, "Sara", 65000),
    (3, "Ahmed", 45000),
    (4, "John", 80000),
    (5, "Maria", 70000),
]
columns = ["id", "employee", "salary"]

df = spark.createDataFrame(data, columns)

# Calculate basic statistics using agg()
stats_df = df.agg(
    sum("salary").alias("total_salary"),
    avg("salary").alias("average_salary"),
    min("salary").alias("minimum_salary"),
    max("salary").alias("maximum_salary"),
    count("id").alias("number_of_employees"),
)

# Display the result
stats_df.show()

spark.stop()
