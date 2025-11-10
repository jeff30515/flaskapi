from flask import Flask, jsonify,json
from flask import request
from flask import redirect  
from flask import render_template
from flask import session
app = Flask(__name__, static_url_path='/', static_folder='public') 
app.secret_key="super secret key"  #設定session所需的密鑰

#網站首頁路由
@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')  #回傳網站首頁內容


#多國語系首頁路由
@app.route('/1')
def index():
    # print("請求方法", request.method)  #印出請求方法
    # print("通訊協定", request.scheme)  #印出請求標頭
    # print("主機名稱", request.host)  #印出請求參數
    # print("請求路徑", request.path)  #印出請求路徑
    # print("完整的網址", request.url)  #印出使用者代理
    # print("瀏覽器和作業系統", request.headers.get('user-agent'))  #印出使用者代理
    print("語言偏好", request.headers.get('accept-language'))  #印出語言偏好
    # print("來源網址", request.headers.get("referrer"))  #印出來源網址
    lang = request.headers.get('accept-language')
    if lang.startswith('zh-TW'):
        return redirect("/zh")  #重新導向到指定網址
    else:
        return redirect("/en")  #重新導向到指定網址

@app.route('/page')
def page():
    return render_template('page.html')  #回傳網站首頁內容

#中文版
@app.route('/zh')
def index_zh():
    return json.dumps({
            "status": "success",
            "text":"白白好笨喔!"},ensure_ascii=False)  #回傳網站首頁內容

#英文版
@app.route('/en')
def index_en():
    return json.dumps({
            "status": "success",
            "text":"BaiBai is so silly!"})  #回傳網站首頁內容

@app.route('/data')
def data():
    sample_data = {
        "name": "白白",
        "age": 5,
        "hobby": ["吃飯", "睡覺", "玩耍"]
    }
    return json.dumps(sample_data,ensure_ascii=False)  #回傳JSON格式的資料

#動態路由
@app.route('/user/<username>')
def show_user_profile(username):
    if username == "白白":
        return "使用者: 白白是最棒的!"  #回傳特定使用者訊息
    
    else:    
        return f"使用者: {username}"  #回傳使用者名稱
    
# @app.route("/show")
# def show():
#     #取得要求字串參數name，預設值為「訪客」
#     name=request.values.get('name', default='訪客', type=str)
#     print("name的值是:", name)
#     #回傳結果
#     return f"歡迎加入養豬場，{name}!"

#利用要求字串參數計算總和
@app.route('/getsum',methods=['POST'])  
def getsum():
    #取得要求字串參數min和max，預設值分別為1和100
    min=request.values.get('min', default=1, type=int)
    print("min的值是:", min)
    max=request.values.get('max', default=100, type=int)
    print("max的值是:", max)
    #計算總和
    result = 0
    for i in range(min, max+1):
        result += i
    #回傳結果
    # return f"{min}到 {max} 的總和是: {result}"
    return render_template("result.html", min=min, max=max, result=result)

@app.route('/redirect')
def index1():
    return redirect("https://www.google.com/")  #重新導向到指定網址


#歡迎路由
@app.route('/show')
def hello():
    name=request.values.get('name', default='訪客', type=str)
    session['name1'] = name  #將名稱存入session
    return f"歡迎加入養豬場，{name}!"


#聊天路由
@app.route('/talk')
def talk():
    Name = session.get('name1')  #從session取得名稱
    if Name:
        return f'你好, 笨狗!'
    else:
        return '你哪位？'

#啟動網站伺服器，可透過port參數指定埠號，預設為5000
app.run(port=3000)