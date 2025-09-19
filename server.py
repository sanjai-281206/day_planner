from flask import Flask,send_file,send_from_directory,make_response,request,render_template,jsonify
import sqlite3
import logic
app=Flask('server')

cookie=set()
cookie_dict=dict()
key="hello"

def cook(u):
    x=logic.generator()
    while True:
        if x in cookie:
            x=logic.generator()
        else:
             cookie.add(x)
             cookie_dict[u]=x
             return x

# def cookedhome(u):
#     return make_response(render_template('homepage.html')).set_cookie(key,cook(u))



@app.route('/')
def home():
    if request.cookies.get(key) in cookie:
        return render_template('homepage.html')
    else:
        return send_from_directory('templates','login.html')

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=="POST":
        j=request.get_json()
        print(j)
        if logic.isAuthOk():
            print(cookie_dict)
            js=jsonify({'message':'welcome'})
            r=make_response(js,200)
            r.set_cookie(key,cook(j['username']))
            return 404,
        else:
            return r

    else:
        return render_template('login.html')
app.run(debug=True)