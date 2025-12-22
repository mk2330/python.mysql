from mysql import connector
cn=connector.connect(host="localhost",port=3306,user="root",password="",database="cmrdb")
cr=cn.cursor()
qry="""select column_name from information_schema.columns where table_schema=database() and table_name='esatbl'"""
try:
    cr.execute(qry)
    rows=cr.fetchall()
    print('No.of.columns:', len(rows[0]))
    print('No.of.rows:', len(rows))
    print('\nFollowing columns values....\n')

    for row in rows:
        print()
        for col in row:
            print(col)
except Exception as e:
    print("\nError:", e)    

try:
    cr.close()
    cn.close()
    print("\nDisconnect MYSQL")
except Exception as e:
    print("\nError:", e)


'''
No.of.columns: 1
No.of.rows: 8

Following columns values....


eid

ename

salary

hra

da

pf

gp

np

Disconnect MYSQL
'''
