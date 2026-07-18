from flask import Flask, render_template_string, jsonify, request
from .generator import Generator
import os

app = Flask(__name__)
generator = Generator()

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🔐 Генератор пароля и ника</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            font-family: 'Segoe UI', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
        .container {
            background: white;
            border-radius: 20px;
            padding: 40px;
            width: 450px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            text-align: center;
        }
        h1 { color: #333; margin-bottom: 10px; font-size: 28px; }
        .subtitle { color: #888; margin-bottom: 30px; font-size: 14px; }
        .result {
            background: #f8f9fa;
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 25px;
        }
        .item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 12px 15px;
            background: white;
            border-radius: 8px;
            margin: 8px 0;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        }
        .item-label { font-weight: 600; color: #555; font-size: 14px; }
        .item-value {
            font-family: 'Courier New', monospace;
            font-size: 16px;
            color: #333;
            flex: 1;
            margin: 0 10px;
            text-align: left;
            word-break: break-all;
        }
        .btn {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 14px 40px;
            font-size: 18px;
            border-radius: 50px;
            cursor: pointer;
            width: 100%;
            font-weight: 600;
            transition: transform 0.2s;
        }
        .btn:hover { transform: scale(1.02); }
        .copy-btn {
            background: #e9ecef;
            border: none;
            cursor: pointer;
            font-size: 14px;
            padding: 5px 12px;
            border-radius: 6px;
            transition: background 0.2s;
        }
        .copy-btn:hover { background: #dee2e6; }
        .footer { margin-top: 20px; color: #adb5bd; font-size: 12px; }
        .toast {
            position: fixed;
            bottom: 30px;
            left: 50%;
            transform: translateX(-50%);
            background: #333;
            color: white;
            padding: 12px 24px;
            border-radius: 8px;
            opacity: 0;
            transition: opacity 0.3s;
            pointer-events: none;
        }
        .toast.show { opacity: 1; }
        .length-control {
            margin: 15px 0;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 10px;
        }
        .length-control label { color: #555; font-size: 14px; }
        .length-control input {
            width: 60px;
            padding: 5px;
            border: 2px solid #ddd;
            border-radius: 6px;
            text-align: center;
            font-size: 14px;
        }
        .length-control input:focus {
            outline: none;
            border-color: #667eea;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔐 Генератор</h1>
        <div class="subtitle">Создайте уникальный ник и надёжный пароль</div>

        <div class="length-control">
            <label for="length">Длина пароля:</label>
            <input type="number" id="length" value="12" min="6" max="32">
        </div>

        <div class="result">
            <div class="item">
                <span class="item-label">👤 Ник:</span>
                <span class="item-value" id="nickname">---</span>
                <button class="copy-btn" onclick="copyText('nickname')">📋</button>
            </div>
            <div class="item">
                <span class="item-label">🔑 Пароль:</span>
                <span class="item-value" id="password">---</span>
                <button class="copy-btn" onclick="copyText('password')">📋</button>
            </div>
        </div>
        <button class="btn" onclick="generate()">🎲 Сгенерировать</button>
        <div class="footer">Нажмите для генерации</div>
    </div>
    <div class="toast" id="toast">Скопировано!</div>

    <script>
        function generate() {
            const length = document.getElementById('length').value || 12;
            fetch(`/generate?length=${length}`)
                .then(response => response.json())
                .then(data => {
                    document.getElementById('nickname').textContent = data.nickname;
                    document.getElementById('password').textContent = data.password;
                });
        }

        function copyText(elementId) {
            const text = document.getElementById(elementId).textContent;
            if (text === '---') return;
            navigator.clipboard.writeText(text).then(() => {
                const toast = document.getElementById('toast');
                toast.textContent = '✅ Скопировано: ' + text;
                toast.classList.add('show');
                setTimeout(() => toast.classList.remove('show'), 2000);
            });
        }

        generate();
    </script>
</body>
</html>
'''


@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)


@app.route('/generate')
def generate():
    length = int(request.args.get('length', 12))
    nickname, password = generator.generate_both(length)
    return jsonify({'nickname': nickname, 'password': password})


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)