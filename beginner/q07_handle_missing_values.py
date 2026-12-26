# 7. Handle Missing Values
# Create this DataFrame:
#     id name age salary
#     1 Ali 25 50000
#     2 Sara NULL 65000
#     3 Ahmed 22 NULL
#     4 John 30 80000
#     5 Maria NULL NULL
# Tasks:
#     Find the number of missing values in each column.
#     Remove rows containing missing values.
#     Replace missing age values with 0 .
#     Replace missing salary values with 0 .
# Concepts:
#     isNull()
#     isNotNull()
#     dropna()
#     fillna()

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum

# 1. Initialize SparkSession
spark = SparkSession.builder.appName("HandleMissingValues").getOrCreate()

# 2. Create the DataFrame
data = [
    (1, "Ali", 25, 50000),
    (2, "Sara", None, 65000),
    (3, "Ahmed", 22, None),
    (4, "John", 30, 80000),
    (5, "Maria", None, None)
]

columns = ["id", "name", "age", "salary"]

df = spark.createDataFrame(data, schema=columns)

# 3. Find missing values in each column
missing_values_count = df.select([
    sum(col(c).isNull().cast("int")).alias(c)
    for c in df.columns
])
missing_values_count.show()

# 4. Remove rows containing missing values
df_no_missing = df.dropna()
df_no_missing.show()

# 5. Replace missing age and salary values with 0
df_filled = df.fillna({
    "age": 0,
    "salary": 0
})
df_filled.show()

# 6. Stop the SparkSession
spark.stop()
