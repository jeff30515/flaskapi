from flask import Flask, jsonify,json
from flask import request
from flask import redirect  
from flask import render_template
from flask import session
import pymongo
from pymongo import MongoClient
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from bson.objectid import ObjectId
uri = "mongodb+srv://jeff30515:anny880618@mycluster.wiczmi9.mongodb.net/?appName=MyCluster"
app = Flask(__name__, static_url_path='/', static_folder='public') 
app.secret_key="super secret key"  #設定session所需的密鑰

client = pymongo.MongoClient(uri, server_api=ServerApi('1'))
db=client.memeber_system  #選擇資料庫
print("資料庫連線成功")

@app.route("/")  #設定路由
def index():
    return render_template("index.html")  #回傳首頁


@app.route("/member", methods=["GET"])
def member():
    if "nickname" in session:  #檢查session中是否有會員資料
        return render_template("member.html")  #回傳會員頁面
    else:
        return redirect("/")  #若無會員資料，重新導向到首頁


@app.route("/signin", methods=["Post"])
def signin():
    email=request.form["email"]  #取得信箱參數
    password=request.form["password"]  #取得密碼參數
    collection=db.users  #選擇資料表
    user=collection.find_one({"$and":[{"email": email, "password": password}]})  #查詢會員資料
    if user != None:
        session["nickname"]=user["nickname"]  #將會員暱稱存入session
        return redirect("/member")  #重新導向到會員頁面
    else:
        return redirect("/error?message=帳號或密碼輸入錯誤")  #重新導向到錯誤頁面

@app.route("/signup", methods=["POST"])
def signup():
    nickname=request.form["nickname"]  #取得表單資料
    email=request.form["email"]
    password=request.form["password"]
    collection=db.users  #選擇資料表
    existing_user=collection.find_one({"email": email})  #檢查信箱是否已存在
    if existing_user != None:
        return redirect("/error?message=信箱已被註冊")
    else:
        collection.insert_one({
            "nickname": nickname,
            "email": email,
            "password": password
        })  #將會員資料插入資料庫
        return redirect("/")

@app.route("/signout", methods=["GET"])
def signout():  
    session.pop("nickname", None)  #清除session中的會員資料
    return redirect("/")  #重新導向到首頁

@app.route("/error", methods=["GET"])
def error():
    message=request.values.get("message", "發生錯誤，請聯絡客服")  #取得錯誤訊息
    return render_template("error.html", message=message)  #回傳錯誤頁面

app.run(port=3000)  #設定埠號為3000