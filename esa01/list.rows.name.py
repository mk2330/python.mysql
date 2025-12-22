from mysql import connector
cn=connector.connect(host="localhost",port=3306,user="root",password="",database="cmrdb")
cr=cn.cursor()
qry="""select*from esatbl"""
try:
    cr.execute(qry)
    rows=cr.fetchall()
    print('No.of.column:', len(rows[0]))
    print('No.of.rows:', len(rows))
    print('\nFollowing rows values....\n')

    for rows in rows:
        print()
        for col in rows:
            print(f'{col: <{15}}', end='')
except Exception as e:
    print("\nError:", e)    

try:
    cr.close()
    cn.close()
    print("\nDisconnect MYSQL")
except Exception as e:
    print("\nError:", e)


'''
No.of.column: 8
No.of.rows: 5

Following rows values....


1001           x5             1800000.00     270000.00      360000.00      630000.00      2430000.00     1800000.00     
1002           x2             1400000.00     210000.00      280000.00      490000.00      1890000.00     1400000.00     
1003           x3             1000000.00     150000.00      200000.00      350000.00      1350000.00     1000000.00     
1004           x4             600000.00      90000.00       120000.00      210000.00      810000.00      600000.00      
1005           x1             400000.00      60000.00       80000.00       140000.00      540000.00      400000.00      
Disconnect MYSQL
'''
