from mysql import connector
cn=connector.connect(host='localhost', port=3306, database='cmrdb', user='root', password='')
cr=cn.cursor()

qry1=""" delete from ertbl where rno=1003"""
qry2=""" delete from ertbl"""
try:
    cr.execute(qry1)
    cn.commit()
    print('\nErased One Row')
except Exception as e:
    print('\nError:', e)

try:
    cr.execute(qry2)
    cn.commit()
    print('\nErased', cr.rowcount, 'Row(s)')
except Exception as e:
    print('\nError:', e)

try:
    cr.close()
    cn.close()
    print('\nDisconnect MYSQL')
except Exception as e:
    print('\nError:', e)

'''

Erased One Row

Erased 5 Row(s)

Disconnect MYSQL
'''
