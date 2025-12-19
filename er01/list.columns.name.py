from mysql import connector
cn=connector.connect(host='localhost', port=3306, database='cmrdb', user='root', password='')
cr=cn.cursor()
qry=""" select column_name from information_schema.columns where table_schema=database() and table_name='ertbl' """
try:
    cr.execute(qry)
    rows=cr.fetchall()
    print('No. of. columns:', len(rows[0]))
    print('No. of. rows:', len(rows))
    print('\nFollowing columns name....\n')
    for row in rows:
        for col in row:
            print(col)
except Exception as e:
    print('\nError:', e)
    
try:
    cr.close()
    cn.close()
    print('\nDisconnect MYSQL')
except Exception as e:
    print('\nError:', e)

'''
No. of. columns: 1
No. of. rows: 7

Following columns name....

rno
sname
m1
m2
total
average
result

Disconnect MYSQL
'''
