
from flask import Flask, render_template, request


app = Flask(__name__, template_folder='.')


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None

    #значения формы по умолчанию
    form_data = {
        'value': '',
        'from_unit': 'celsius',
        'to_unit': 'fahrenheit',
    }

    if request.method == 'POST':
        #сохраняю введённые данные, чтобы вернуть их в форму
        form_data = {
            'value': request.form.get('value', ''),
            'from_unit': request.form.get('from_unit', 'celsius'),
            'to_unit': request.form.get('to_unit', 'fahrenheit'),
        }

        try:
            value = float(form_data['value'])
            converted = convert(value, form_data['from_unit'], form_data['to_unit'])
            result = round(converted, 2)
        except ValueError:
            error = "Ошибка: введите корректное число"
        except Exception as e:
            error = f"Ошибка: {e}"

    return render_template(
        'index.html',
        result=result,
        error=error,
        form_data=form_data,
        units=UNITS,
    )


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)