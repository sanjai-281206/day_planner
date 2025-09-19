import sqlite3
conn=sqlite3.connect("dayplanner.db")
cursor=conn.cursor()
while True:
    x=input()
    try:
        cursor.execute(x)
        conn.commit()
    except:
        print("query error")
    if(x.split()[0]=="SELECT"):
        y=cursor.fetchall()
        for i in y:
            print(y[1])
    else:
        print("query executed successfully")
