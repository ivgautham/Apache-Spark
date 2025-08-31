#Importing the packages
import os
from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, IntegerType, StringType
import pyspark.sql.functions as func

# Set path to your real Python executable
os.environ["PYSPARK_PYTHON"] = r"C:\Users\inbamoor\AppData\Local\Programs\Python\Python311\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"C:\Users\inbamoor\AppData\Local\Programs\Python\Python311\python.exe"


#Creating the SparkSession
spark = SparkSession.builder.appName("FirstApp").getOrCreate()

#Defining schema for your DataFrame
myschema = StructType([\
                       StructField("userID", IntegerType(), True),
                       StructField("name", StringType(), True),
                       StructField("age",IntegerType(), True),
                       StructField("friends",IntegerType(), True),
                        ])

#Creating DataFrame on a CSV file
people = spark.read.format("csv")\
    .schema(myschema)\
    .option("path",r"D:\Gowtham\learnings\my_project\pyspark\fakefriends.csv")\
    .load()

#Total Count before transformation
print(people.count())

#Performing all thetransformations
output = people.select(people.userID,people.name\
                       ,people.age,people.friends)\
         .where(people.age < 30).withColumn('timestamp', func.current_timestamp())\
         .orderBy(people.userID)

output.show(5)

#taking the count of o/p DataFrame
total_count = output.count()
print(total_count)

#Creating a Temp View
output.createOrReplaceTempView("peoples")

#Running a simple Spark SQL query
final_output = spark.sql("select name,age,friends,timestamp from peoples")

final_output.printSchema()
final_output.show()

