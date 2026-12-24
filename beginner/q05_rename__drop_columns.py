# 5. Rename and Drop Columns
# Using the DataFrame from Exercise 4:
#     Tasks:
#         Rename salary to monthly_salary .
#         Create annual_salary .
#         Remove the original id column.
#         Display the final DataFrame.
# Concepts:
#     withColumnRenamed()
#     drop()

from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# 1. Initialize SparkSession
spark = SparkSession.builder.appName("RenameDropColumns").getOrCreate()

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

# 3. Rename 'salary' to 'monthly_salary'
df_renamed = df.withColumnRenamed("salary", "monthly_salary")

# 4. Create 'annual_salary' column
df_final = df_renamed.withColumn(
    "annual_salary",
    col("monthly_salary") * 12
)

# 5. Drop the original 'id' column
df_final = df_final.drop("id")

# 6. Display the final DataFrame
df_final.show()

# 7. Stop the SparkSession
spark.stop()