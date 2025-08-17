import mysql.connector as sql
conn = sql.connect(host ='localhost',user ='root',password ='2005',database ='ccms')
if conn.is_connected():
    print("successfully connected")
c1=conn.cursor()
c1.execute('create table customer(Customer_ID int NOT NULL AUTO_INCREMENT,Customer_name varchar(20),Age int,Address varchar(100),Phone_no varchar(10),Email_ID varchar(30), PRIMARY KEY(Customer_ID))')
c1.execute('create table Bill(Customer_name varchar(20),Time_accessed_in_min int,Total_charges int)')
print("Table created")

                  

