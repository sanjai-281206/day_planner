from flask import Flask,render_template,request,redirect,url_for,jsonify,make_response,send_file
from database import init_db
import random
from datetime import datetime,timedelta

app=Flask(__name__)



def generator():
    x='qwertyuiopasdfghjklzxcvbnm1234567890'
    s=''
    for i in range(6):
        s+=random.choice(x)
    return s

def respondhome(newuser):
    
    k=generator()
    b=init_db()
    cursor=b.cursor()
    cursor.execute("UPDATE userdetails SET cookie=? WHERE username=?",(k,newuser))
    b.commit()
    b.close()
    r=make_response(jsonify({"message":"success","redirect":"/usersignin"}))
    r.set_cookie("cookie",k,path="/",httponly=True,secure=False,samesite="Strict",expires=datetime.utcnow()+timedelta(days=30))
    
    return r

@app.route('/')
def login():
    a=request.cookies.get("cookie")
    if a:
        return render_template("homepage.html")
    else:
        return render_template("homepage.html")
@app.route('/home',methods=['POST','GET'])
def log():
    if request.method=='POST':
          c=request.cookies.get("cookie")
          if c:
               return render_template("homepage.html")
          data=request.get_json()
          if not data:
              return jsonify({"error":"no data"}),400
          username=data.get('username')
          password=data.get('password')
          print("hello")
          if len(username)<8 or len(password)<8:
              return jsonify({"error":"Both credentials should be of 8 or morre characters"}),400
          a=init_db()
          cursor=a.cursor()
          cursor.execute("""SELECT * FROM userdetails where username=?""",(username,))
          r=cursor.fetchone()
          a.close()
          if not r:
               
              return jsonify({"error":"invalid credentials"}),401
          if r:
              if password!=r[1]:
                  return jsonify({"error":"wrong credentials"}),401
              else:
                  return jsonify({"message":"WELCOME","redirect":"/home"}),200
    else:
        b=request.cookies.get("cookie")
        if b:
           return jsonify({"message":"WELCOME","redirect":"/home"}),200
        return jsonify({"error":"invalid credentials"}),401
    
@app.route('/task',methods=['POST','GET'])
def task():
    if request.method=='POST':
      data=request.get_json()
      if not data:
          return jsonify({"error":"no data"}),404
      todaytask=data.get('today',"").strip()
      if not todaytask:
          return jsonify({"error":"Fill the task"}),404
          
      else:
          a=init_db()
          cursor=a.cursor()
          cursor.execute("INSERT INTO TASK(TASK) VALUES(?) ",(todaytask,))
          a.commit()
          a.close()
          return jsonify({"message":todaytask,"redirect":"/task"}),201
          

    c=request.cookies.get("cookie")   
    if c:
       b=init_db()
       cursor=b.cursor()
       cursor.execute("SELECT TASK FROM TASK")
       r=cursor.fetchall()
       b.close()
       task=[rows[0] for rows in r]
       return jsonify({"tasks":task}),200
    else:
       return jsonify({"error":"no cookie"}),404

    
@app.route('/remain',methods=['GET','POST'])
def remainder():
    if request.method=='POST':
        a=request.get_json()
        if not a:
          return jsonify({"error":"No data"}),404
        
        
        event=a.get('event')
        date=a.get('remainder')
        b=init_db()
        cursor=b.cursor()
        cursor.execute("INSERT INTO adddate(event,remainder) VALUES(?,?)",(event,date))
        b.commit()
        b.close()
        return jsonify({"message":"done","redirect":"/remain"}),201
    c=request.cookies.get("cookie")
    if c:
        d=init_db()
        cursor=d.cursor()
        cursor.execute("SELECT * FROM adddate")
        r=cursor.fetchall()
        rem=[{"event":r[0],"remain":r[1]} for rows in r]
        d.close()
        return jsonify({rem}),200
    else:
        return jsonify({"error":"no data"}),404
    return render_template("ho"
    "")

        
        

        
        
@app.route('/signin')
def signin():
    return render_template("signin.html")

@app.route('/usersignin',methods=['GET','POST'])
def usersignin():
    if request.method=='POST':
        data=request.get_json()
        if not data:
            return jsonify({"error":"No data"}),400
        newuser=data.get('newuser')
        newpass=data.get('newp')
        repass=data.get('repass')
        if len(newpass)<8 or len(newuser)<8:
            return jsonify({"error":"password and username should be of 8 characters"}),400
        if newpass!=repass:
            return jsonify({"error":"Both password should be same"}),400
        
        a=init_db()
        cursor=a.cursor()
        cursor.execute("SELECT * from userdetails where username=?",(newuser,))
        r=cursor.fetchone()
        a.close()
        if r:
            return jsonify({"error":"username already exists"}),409
        if not r:
            a=init_db()
            cursor=a.cursor()
            cursor.execute("INSERT INTO userdetails (username,password,cookie) VALUES (?,?,?)",(newuser,newpass,""))
            a.commit()
            a.close()
            return respondhome(newuser)
    return render_template("homepage.html")
    





if __name__=='__main__':
    app.run(debug=True,port=5000,host="0.0.0.0")