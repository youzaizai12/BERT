from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
import os
import time

# 导入问答系统
from qa_system import answer as qa_answer

app = Flask(__name__, template_folder='templates')
CORS(app)


# 添加这个路由，让 /image/ 路径可以访问到上级目录的 image 文件夹
@app.route('/image/<path:filename>')
def serve_image(filename):
    # 从当前文件的上级目录（project1.0）的 image 文件夹中获取图片
    return send_from_directory(os.path.join(os.path.dirname(__file__), 'image'), filename)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/chat', methods=['POST'])
def chat():
    """问答接口"""
    start_time = time.time()

    try:
        data = request.get_json()
        question = data.get('question', '').strip()

        if not question:
            return jsonify({'success': False, 'error': '问题不能为空'}), 400

        # 打印请求日志
        print("\n" + "=" * 60)
        print(f"📝 收到问题: {question}")
        print("-" * 60)

        # 调用问答系统
        result = qa_answer(question)

        # 计算响应时间
        elapsed_time = time.time() - start_time

        # 打印响应日志
        print(f"✅ 回答生成成功")
        print(f"⏱️  响应时间: {elapsed_time:.2f}秒")
        print("=" * 60)

        return jsonify({
            'success': True,
            'question': question,
            'answer': result,
            'response_time': round(elapsed_time, 2)
        })

    except Exception as e:
        print(f"❌ 错误: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/health', methods=['GET'])
def health():
    """健康检查接口"""
    return jsonify({
        'status': 'running',
        'system': 'qa_system',
        'timestamp': time.time()
    })


if __name__ == '__main__':
    print("\n" + "=" * 70)
    print("🎬 吉卜力动画智慧问答系统")
    print("=" * 70)
    print("\n📌 系统说明:")
    print("   🟢 使用 qa_system.py - 通用问答系统")
    print("      • 性格、能力、年龄、外貌、身份查询")
    print("      • 角色列表、剧情简介、关系查询")
    print("      • 别名查询、电影出处")
    print("      • 角色介绍、多问题处理")
    print("\n" + "-" * 70)
    print("📍 访问地址: http://localhost:5000")
    print("🔧 健康检查: http://localhost:5000/api/health")
    print("=" * 70 + "\n")

    app.run(host='0.0.0.0', port=5000, debug=True)