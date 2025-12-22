from mysql import connector
cn=connector.connect(host='127.0.0.1', port=3306, database='', user='root', password='')
cr=cn.cursor()
cr.execute(""" Show databases """)
for dn in cr:
    print(dn[0])
cr.close()
cn.close()


'''
cmrdb
dbspr
information_schema
mysql
performance_schema
phpmyadmin
test
'''
