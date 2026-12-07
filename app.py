from flask import Flask, request, render_template
import os

app = Flask(__name__)

# Главная страница (показывает форму)
@app.route('/')
def index():
    return render_template('index.html')

# Обработка данных из формы
@app.route('/calculate', methods=['POST'])
def calculate():
    # Получаем числа и операцию из формы
    try:
        a = float(request.form.get('num1', 0))
        b = float(request.form.get('num2', 0))
    except ValueError:
        return render_template('index.html', result="Ошибка: введите числа!")

    op = request.form.get('operation')

    if op == '+': res = a + b
    elif op == '-': res = a - b
    elif op == '*': res = a * b
    elif op == '/':
        if b == 0:
            return render_template('index.html', result="Ошибка: деление на ноль!")
        res = a / b
    else:
        res = "Неизвестная операция"

    # Возвращаем результат на ту же страницу
    return render_template('index.html', result=f"Результат: {res}")

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)