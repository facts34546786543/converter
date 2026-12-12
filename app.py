import os

from flask import Flask, render_template, request

app = Flask(__name__)


def compute(a, b, op):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "**":
        return a ** b
    if op == "/":
        if b == 0:
            raise ZeroDivisionError
        return a / b
    raise ValueError("Неизвестная операция")


def fmt(x):
    # 5.0 -> 5, 0.1+0.2 -> 0.3
    return f"{x:.10g}"


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", result=None, form={})


@app.route("/calculate", methods=["GET", "POST"])
def calculate():
    if request.method == "GET":
        return render_template("index.html", result=None, form={})

    form = {
        "num1": request.form.get("num1", ""),
        "num2": request.form.get("num2", ""),
        "operation": request.form.get("operation", "+"),
    }

    try:
        a = float(form["num1"].replace(",", "."))
        b = float(form["num2"].replace(",", "."))
    except ValueError:
        return render_template("index.html", result="Ошибка: введите числа!", form=form)

    try:
        res = compute(a, b, form["operation"])
    except ZeroDivisionError:
        return render_template("index.html", result="Ошибка: деление на ноль!", form=form)
    except ValueError as e:
        return render_template("index.html", result=f"Ошибка: {e}", form=form)

    return render_template("index.html", result=f"Результат: {fmt(res)}", form=form)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
