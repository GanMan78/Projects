nstr='hi hello hi'
w='hi'

def findpos(strr,s):
    i=j=0
    ns=strr.split(' ')
    print(ns)
    while i< len(strr)-1:
        if str(strr[i]+strr[i+1])==s:
            print(i,i+1)
        i+=1
    while j< len(ns):
        if ns[j]==s:
            print(j)
        j+=1
    print([x for x in range(1,11)])

if __name__=="__main__":
    findpos(nstr,w)


# import sparkContext from pyspark

# sc=spark.sparkContext()
# df=sc.read.csv("path")

# result=df.dropDuplicates()

# select salary from (select salary from table order by salary desc limit 2) order by asc limit 1
    
#SELECT MAX(SALARY) FROM Employee WHERE SALARY < (SELECT MAX(SALARY) FROM Employee);

#select salary, rank() over (partition by department order by salary desc) as rn from employee where rn=1
    
# from pyspark.sql import SparkSession

# sc=SparkSession.builder().master().appName().getOrCreate()
# df=sc.read.csv('path', mode='permissive')
# data=[('gan','male','22'),
#       ('nik','female','21')]
# columns=['name','gender','age']
# df=sc.createDataFrame(data,columns)

# https://github.com/AbsaOSS/spline-spark-agent/issues/602
# https://github.com/AbsaOSS/spline-spark-agent/discussions/394
# https://github.com/AbsaOSS/spline-spark-agent/blob/develop/examples/src/main/python/python_example.py

# Transformations
# Narrow --> Filter,Drop, Coalsce
# Wide --> Distinct,groupby, repartion, aggregate, join

