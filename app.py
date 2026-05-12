from flask import Flask, render_template, send_file, jsonify
import time

app = Flask(__name__)

# 1. 主页路由：显示下载界面
@app.route('/')
def index():
    return render_template('index.html')

# 2. 下载路由：点击按钮后触发
@app.route('/download')
def download_file():
    # 这里我们模拟一个“正在下载”的延迟，增加仪式感
    time.sleep(2) 
    # 请确保你在 downloads 文件夹里真的放了一个叫 nobejs_setup.exe 的文件
    # 如果没有，它会报错，这也是一种“梗”（指软件运行崩溃）
    try:
        return send_file('downloads/nobejs_setup.exe', as_attachment=True)
    except FileNotFoundError:
        return "错误 404：你的智商余额不足，无法下载该文件。", 404

# 3. 隐藏彩蛋接口
@app.route('/api/v114514')
def secret():
    return jsonify({"message": "这里是野兽先辈的秘密基地", "version": "v114514"})

if __name__ == '__main__':
    print("🚀 Nobe.js 服务器已启动！请访问 http://127.0.0.1:5000")
    app.run(debug=True)