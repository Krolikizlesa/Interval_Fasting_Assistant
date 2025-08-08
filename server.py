from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Сервер работает!", 200

if __name__ == '__main__':
    # Вариант A: Стандартный запуск
    app.run(host='0.0.0.0', port=8000, debug=True)

    # ИЛИ Вариант B: С явным указанием сервера
    # from werkzeug.serving import run_simple
    # run_simple('0.0.0.0', 8000, app)
