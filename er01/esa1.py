from mysql import connector
cn=connector.connect(host="localhost",port=3306,user="root",password="",database="cmrdb")
cr=cn.cursor()

qry1=""" drop table if exists esatbl """
qry2=""" create table if not exists esatbl(
eid int primary key auto_increment,
ename varchar(5) not null,
salary decimal(11, 2) unsigned default 0
)auto_increment=1001
"""
try:
    cr.execute(qry1)
    print("\nErased 'esatbl' table")
except Exception as e:
    print("\nError:", e)


try:
    cr.execute(qry2)
    print("\nCreated 'esatbl' table")
except Exception as e:
    print("\nError:", e)


try:
    cr.close()
    cn.close()
    print("\nDisconnect MYSQL")
except Exception as e:
    print("\nError:", e)




