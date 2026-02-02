from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# --------------------------------------------------
# Step-1: Create Spark Session
# --------------------------------------------------
spark = SparkSession.builder \
    .appName("KaggleDataCleaningTask") \
    .getOrCreate()

# --------------------------------------------------
#  Step-2: Read kaggle Raw Dataset
# --------------------------------------------------
input_path = "input_data/data.csv"

df = spark.read.csv(
    input_path,
    header=True,
    inferSchema=True
)

print("Initial Record Count:",df.count())
df.show()

# --------------------------------------------------
# Step-3: Handle Missing Values
# --------------------------------------------------
# Drop rows where critical columns are null
df_no_nulls = df.dropna(subset=["CustomerID","Description"])

# --------------------------------------------------
# Step-4: Remove Invalid Records
# --------------------------------------------------#
# Quantity and UnitPrice should be positive
df_valid = df_no_nulls.filter(
    (col("Quantity") >0) & (col("UnitPrice") > 0)
)

# --------------------------------------------------
# Step-5: Remove Duplicate Record
# --------------------------------------------------
df_cleaned = df_valid.dropDuplicates()

print("Cleaned Record Count:",df_cleaned.count())
df_cleaned.show()

# --------------------------------------------------
# Step-6: Save Output (Windows-Safe Method)
# --------------------------------------------------
pdf = df_cleaned.toPandas()

output_file = "output_data/cleanded_data1.csv"
pdf.to_csv(output_file,index=False)

print("Cleaned data saved at:", output_file)

# --------------------------------------------------
# Step-7: Stop Spark
# --------------------------------------------------
spark.stop()