#載入套件
import pymongo
from pymongo import MongoClient
from flask import Flask, jsonify,json
from flask import request
from flask import redirect
from flask import render_template
from flask import session
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from bson.objectid import ObjectId

uri = "mongodb+srv://jeff30515:anny880618@mycluster.wiczmi9.mongodb.net/?appName=MyCluster"
# Create a new client and connect to the server
db = MongoClient(uri, server_api=ServerApi('1'))


# Send a ping to confirm a successful connection
# try:
#     client.admin.command('ping')
#     print("Pinged your deployment. You successfully connected to MongoDB!")
# except Exception as e:
#     print(e)

collection = db.mywebsite.users #選擇資料庫與資料表
#新增資料
result = collection.insert_many([{
    "email": "mai@gmail.com",
    "name": "小埋"   
},{
    "email": "gobulin@gmail.com",
    "name": "哥布林"
}])
print("資料新增成功")
print("新增資料的ID為:", result.inserted_ids)


#取得第一筆資料
collection = db.mywebsite.users #選擇資料表
data = collection.find_one()
print(data)
#查詢資料
collection = db.mywebsite.users #選擇資料表
data = collection.find_one({"name": "小埋"})
print(data["_id"])
print(data["email"])
#查詢資料方法二
collection = db.mywebsite.users #選擇資料表
data = collection.find_one(ObjectId("690b0572e19e5555e337feb8"))
print(data["_id"])
print(data["email"])


#取得所有文件資料
collection = db.mywebsite.users #選擇資料表
everybody = collection.find()
print(everybody)
for body in everybody:
    print(body)


#覆蓋或新增資料
collection = db.mywebsite.users #選擇資料表
result = collection.update_one(
    {"name": "小埋"},  #查詢條件    
    {"$set": {"email": "mai@gmail.com"}}) #設定要修改的欄位
# result = collection.update_many({},{"$set": {"active": True}}) #全部文件新增active欄位，值為True
print(result.matched_count, "筆資料符合條件")
print(result.modified_count, "筆資料被修改了")
#  $set: 設定欄位值
#  $unset: 刪除欄位
#  $inc: 增加數值欄位
#  $mul: 乘以數值欄位


#刪除資料
collection = db.mywebsite.users #選擇資料表
result = collection.delete_one({"name": "哥布林"})  #刪除符合條件的第一筆資料
# collection.delete_many({"active": False})  #刪除符合條件的所有資料
print(result.deleted_count, "筆資料被刪除")


#查詢資料
collection = db.mywebsite.users #選擇資料表
data = collection.find.one({"name": "小埋"})
##查詢年齡大於等於18的文件
cursor = collection.find({"age": {"$gte": 18}}) 
print(cursor)
for doc in cursor:
   print(doc)

print(data)


#查詢多重條件資料
collection = db.mywebsite.users #選擇資料表
data = collection.find_one({"$and": [{"name": "小埋"}, {"email": "mai@gmail.com"}]})
print(data)
#  $and: 並且

#  $or: 或者
collection = db.mywebsite.users #選擇資料表
data = collection.find_one({"$or": [{"name": "小埋"}, {"email": "mai@gmail.com"}]})
for doc in data:
   print(doc)

#  $not: 非
#  $in: 包含於某個陣列
#  $nin: 不包含於某個陣列



#排序資料
collection = db.mywebsite.users #選擇資料表
#依name欄位遞增排序
cursor = collection.find().sort("name", pymongo.ASCENDING)  
#依name欄位遞減排序
cursor = collection.find({},sort=[("name", pymongo.DESCENDING)])
for doc in cursor:
    print(doc) 


