from mysql import connector
cn=connector.connect(host="localhost",port=3306,user="root",password="",database="cmrdb")
cr=cn.cursor()
qry1="""delete from esatbl where eid=1004"""
qry2="""delete from esatbl"""
try:
    cr.execute(qry1)
    cn.commit()
    print('\nErased One Row')
except Exception as e:
    print("\nError:", e)
try:
    cr.execute(qry2)
    cn.commit()
    print('\nErased', cr.rowcount,'Row(s)')
except Exception as e:
    print("\nError:", e)  

try:
    cr.close()
    cn.close()
    print("\nDisconnect MYSQL")
except Exception as e:
    print("\nError:", e)

'''
Erased One Row

Erased 0 Row(s)

Disconnect MYSQL
'''
