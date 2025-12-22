from mysql import connector
cn=connector.connect(host="localhost",port=3306,user="root",password="",database="cmrdb")
cr=cn.cursor()
qry1="""insert into esatbl(eid, ename, salary)
values
(1001, 'x5', 1600000)"""
qry2="""
insert into esatbl(eid, ename, salary)
values
(1002, 'x2', 1200000),
(1003, 'x3', 800000),
(1004, 'x4', 400000),
(1005, 'x1', 200000)
"""
try:
    cr.execute(qry1)
    print("\nOne row affected")
except Exception as e:
    print("\nError:", e)

try:
    cr.execute(qry2)
    cn.commit()
    print("\nAffected rows:", cr.rowcount)
except Exception as e:
    print("\nError:", e)

try:
    cr.close()
    cn.close()
    print("\nDisconnect MYSQL")
except Exception as e:
    print("\nError:", e)


'''
One row affected

Affected rows: 4

Disconnect MYSQL
'''
