from pyspark.sql import SparkSession
from lib.ConfigReader import get_pyspark_conf

def get_spark_session(env):
    if env == "LOCAL":
        return SparkSession.builder \
            .config(conf=get_pyspark_conf(env)) \
            .config('spark.driver.extraJavaOptions',
                    '-Dlog4j.configurationFile=file:log4j2.properties') \
            .master("local[2]") \
            .getOrCreate()
    else:
        return SparkSession.builder \
            .config(conf=get_pyspark_conf(env)) \
            .enableHiveSupport() \
            .getOrCreate()