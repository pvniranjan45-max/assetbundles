import dlt

@dlt.table
def transfromed():
    return spark.range(10)