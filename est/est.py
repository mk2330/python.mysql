from mysql import connector
cn=connector.connect(host="localhost", port=3306, user='root', password='', database='dbcmr')
cr=cn.cursor()
qry1= """ drop table if exists tblest """
qry2= """ create table if not exists tblest
(
eid int primary key auto_increment,
ename varchar(5) not null,
esal decimal(11, 2) default 0,
tax10 decimal(8, 2) as (if(esal > 500000,250000, if(esal > 250000, esal - 250000, 0)) * 10.0 /100),
tax20 decimal(8, 2) as (if(esal > 1000000, 500000, if(esal > 500000, esal - 500000, 0)) * 20.0 /100),
tax30 decimal(8, 2) as (if(esal > 1000000, esal - 1000000, 0) * 30.0 /100),
tottax decimal(11,2) as (tax10 + tax20 + tax30),
np decimal(11,2) as (esal - tottax)
)auto_increment=1001;
"""
qry3=""" insert into tblest(ename, esal)
values
('x5', 1600000),
('x4', 1200000),
('x3', 800000),
('x2', 400000),
('x1', 200000)
"""
qry4=""" update tblest set esal=500000 where eid=1002 """

qry5=""" select * from tblest """

qry6=""" select column_name from information_schema.columns where table_schema=database() and table_name='tblest' """

qry7=""" delete from tblest where eid=1003 """

try:
    cr.execute(qry1)
    cn.commit()
    print("\nErased 'tblest' table")

    cr.execute(qry2)
    cn.commit()
    print("\nCreate 'tblest' table")

    cr.execute(qry3)
    cn.commit()
    print("\nAffected rows:", cr.rowcount)

    cr.execute(qry4)
    cn.commit()
    print("\nAffected rows:", cr.rowcount)

    cr.execute(qry5)
    rows=cr.fetchall()
    print('No.of.Column:', len(rows[0]))
    print('No.of.Rows:', len(rows))
    print('\nFollowing rows values....\n')

    for row in rows:
        print()
        for col in row:
            print(f'{col: <{12}}', end='')

    cr.execute(qry6)
    rows=cr.fetchall()
    print('No.of.Column:', len(rows[0]))
    print('No.of.Rows:', len(rows))
    print('\nFollowing Columns Name....\n')

    for row in rows:
        for col in row:
            print(col)

    cr.execute(qry7)
    cn.commit()
    print('\nErased One Row')
    print('\nErased', cr.rowcount, 'Rows(S)')

except Exception as e:
    print("\nError:", e)


cr.close()
cn.close()
print('\nDisconnect MYSQL')

'''
Erased 'tblest' table

Create 'tblest' table

Affected rows: 5

Affected rows: 1

No.of.Column: 8
No.of.Rows: 5

Following rows values....


1001        x5          1600000.00  25000.00    100000.00   180000.00   305000.00   1295000.00  
1002        x4          500000.00   25000.00    0.00        0.00        25000.00    475000.00   
1003        x3          800000.00   25000.00    60000.00    0.00        85000.00    715000.00   
1004        x2          400000.00   15000.00    0.00        0.00        15000.00    385000.00   
1005        x1          200000.00   0.00        0.00        0.00        0.00        200000.00   

Following Columns Name....

eid
ename
esal
tax10
tax20
tax30
tottax
np

Erased One Row

Erased 1 Rows(S)

Disconnect MYSQL


'''
