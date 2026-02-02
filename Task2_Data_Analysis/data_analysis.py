from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, avg, count

# --------------------------------------------------
# STEP 1: Create Spark Session
# --------------------------------------------------
spark = SparkSession.builder \
    .appName("KaggleDataAnalysisTask") \
    .getOrCreate()

# --------------------------------------------------
# STEP 2: Read Cleaned Dataset
# --------------------------------------------------
input_path = r"E:\\Data Analysis Internship\\task1_data_cleaning\\output_data\\cleanded_data1.csv"

df = spark.read.csv(
    input_path,
    header=True,
    inferSchema=True
)

print("Total Records:", df.count())
df.show(5)

# --------------------------------------------------
# STEP 3: FILTER DATA
# Example: Keep only valid sales
# --------------------------------------------------
filtered_df = df.filter(
    (df.Quantity > 0) & (df.UnitPrice > 0)
)

print("Filtered Records:", filtered_df.count())

# --------------------------------------------------
# STEP 4: ADD TOTAL SALES COLUMN
# --------------------------------------------------
df_sales = filtered_df.withColumn(
    "TotalSales",
    filtered_df.Quantity * filtered_df.UnitPrice
)

# --------------------------------------------------
# STEP 5: GROUP & AGGREGATE
# Country-wise analysis
# --------------------------------------------------
result_df = df_sales.groupBy("Country").agg(
    count("InvoiceNo").alias("total_transactions"),
    sum("TotalSales").alias("total_sales"),
    avg("TotalSales").alias("average_sales")
)

result_df.show(10)

# --------------------------------------------------
# STEP 6: SAVE OUTPUT (WINDOWS SAFE)
# --------------------------------------------------
pdf = result_df.toPandas()

output_file = "output_data/analysis_result.csv"
pdf.to_csv(output_file, index=False)

print("Analysis result saved at:", output_file)

# --------------------------------------------------
# STEP 7: Stop Spark
# --------------------------------------------------
spark.stop()
