from mysql import connector
cn=connector.connect(host="localhost",port=3306,user="root",password="",database="cmrdb")
cr=cn.cursor()

qry1="""drop table if exists esatbl"""
qry2="""
create table if not exists esatbl
(
eid int primary key auto_increment,
ename varchar(5) not null,
salary decimal(11, 2) unsigned default 0,
hra decimal(11, 2) as(salary*15/100),
da decimal(11, 2) as(salary*20/100),
pf decimal(11, 2) as(salary*35/100),
gp decimal(11, 2) as(salary + hra + da),
np decimal(11, 2) as(gp - pf)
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

'''
Erased 'esatbl' table

Created 'esatbl' table

Disconnect MYSQL
'''
