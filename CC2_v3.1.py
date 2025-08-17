import re
import mysql.connector as sql
conn = sql.connect(host ='localhost',user ='root',password ='2005',database ='ccms')
if conn.is_connected():
    print("successfully connected")
c1=conn.cursor()
def solve(s):
    pat = "^[a-zA-Z0-9-_]+@[a-zA-Z0-9]+\.[a-z]{1,3}$"
    if re.match(pat,s):
        return True
    else:
        return False
    
while True:
    print("******** TALIBAN CYBER CAFE WELCOMES YOU **********")
    print("CYBER CAFE MANAGEMENT SYSTEM")
    print("1.Customer details")
    print("2.Bill")
    print("3.Customers detail view")
    print("4.Quit")
    a=int(input("Enter your choice :"))
    
    if a==1:
        name=input("Enter your name :")
        age=int(input("Enter your age :"))
        address=input("Enter your residential address :")
        phone_no=int(input("Enter your phone number :"))
        A=str(phone_no)
        if len(A)!=10:
            print("             INVALID PHONE NUMBER                ")
            continue
        email_id=input("Enter your Email ID :")
        check=solve(email_id)
        if check!=True:
            print("             INVALID EMAIL_ID                ")
            continue
        ty="INSERT INTO customer (Customer_name,Age,Address,Phone_no,Email_ID) VALUES ('{}','{}','{}','{}','{}')".format(name,age,address,phone_no,email_id)
        c1.execute(ty)
        conn.commit()    
        print("             THANK YOU VISIT AGAIN               ")
  
    if a==2:
        name=input("Enter your name :")
        time=int(input("Enter the time you accessed cyber cafe in minutes :"))
        total=time*0.5
        qw="insert into Bill values('{}',{},{})".format(name,time,total)
        c1.execute(qw)
        conn.commit()
        print("Please pay Rs.",total)
        print("Type 'yes' to pay your bill or 'no' to pay it later")
        b=input("Type 'yes' or 'no':")
        if b=="yes":
             print("Bill paid successfully")
             print("                THANK YOU VISIT AGAIN")
        else:
            print("Bill not paid,pay the bill to leave the place")
    if a==3:
        phone_no=input("Enter the phone number of the customer you want to search :")
        if len(phone_no)!=10:
            print("             INVALID PHONE NUMBER                ")
            continue
        ea="select * from customer where Phone_no=" + str(phone_no)
        c1.execute(ea)
        data=c1.fetchall()
        for row in data:
            print("Name:",row[1])
            print("Age:",row[2])
            print("Address:",row[3])
            print("Phone number:",row[4])
            print("Email ID:",row[5])
        print("                 THANK YOU VISIT AGAIN")
    if a==4:
        print("                 THANK YOU VISIT AGAIN")
        break
