
from pyspark.sql import SparkSession 

from pyspark.sql import functions as F 

schema = ['Name', 'Id']
data = [('ahmed', 209), ('ali', 23), ('omar', 349)]

spark = SparkSession.builder.appName('Hello App').getOrCreate()


df = spark.createDataFrame(data, schema)

df.show()