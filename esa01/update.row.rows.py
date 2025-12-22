from mysql import connector
cn=connector.connect(host="localhost",port=3306,user="root",password="",database="cmrdb")
cr=cn.cursor()
qry1="""update esatbl set eid=1003 where salary=400000"""
qry2="""update esatbl set salary=salary+100000"""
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

Affected rows: 5

Disconnect MYSQL
'''
