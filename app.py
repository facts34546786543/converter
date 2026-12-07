from flask import Flask, render_template, request
import os

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None

    form_data = {
        'category': 'length',
        'value': '',
        'from_unit': 'm',
        'to_unit': 'km',
    }

    if request.method == 'POST':
        form_data['category'] = request.form.get('category')
        form_data['value'] = request.form.get('value')
        form_data['from_unit'] = request.form.get('from_unit')
        form_data['to_unit'] = request.form.get('to_unit')

        try:
            value = float(form_data['value'])
            cat = form_data['category']
            f_unit = form_data['from_unit']
            t_unit = form_data['to_unit']

            if cat == 'length':
                if f_unit == 'mm':
                    v_m = value * 0.001
                elif f_unit == 'cm':
                    v_m = value * 0.01
                elif f_unit == 'm':
                    v_m = value
                elif f_unit == 'km':
                    v_m = value * 1000.0
                elif f_unit == 'inch':
                    v_m = value * 0.0254
                elif f_unit == 'ft':
                    v_m = value * 0.3048
                elif f_unit == 'mile':
                    v_m = value * 1609.344

                if t_unit == 'mm':
                    converted = v_m / 0.001
                elif t_unit == 'cm':
                    converted = v_m / 0.01
                elif t_unit == 'm':
                    converted = v_m
                elif t_unit == 'km':
                    converted = v_m / 1000.0
                elif t_unit == 'inch':
                    converted = v_m / 0.0254
                elif t_unit == 'ft':
                    converted = v_m / 0.3048
                elif t_unit == 'mile':
                    converted = v_m / 1609.344

                result = f"{round(converted, 6):g}"

            elif cat == 'mass':
                if f_unit == 'mg':
                    v_kg = value * 0.000001
                elif f_unit == 'g':
                    v_kg = value * 0.001
                elif f_unit == 'kg':
                    v_kg = value
                elif f_unit == 't':
                    v_kg = value * 1000.0
                elif f_unit == 'lb':
                    v_kg = value * 0.453592
                elif f_unit == 'oz':
                    v_kg = value * 0.0283495

                if t_unit == 'mg':
                    converted = v_kg / 0.000001
                elif t_unit == 'g':
                    converted = v_kg / 0.001
                elif t_unit == 'kg':
                    converted = v_kg
                elif t_unit == 't':
                    converted = v_kg / 1000.0
                elif t_unit == 'lb':
                    converted = v_kg / 0.453592
                elif t_unit == 'oz':
                    converted = v_kg / 0.0283495

                result = f"{round(converted, 6):g}"

            elif cat == 'temperature':
                if f_unit == 'c':
                    v_c = value
                elif f_unit == 'f':
                    v_c = (value - 32) * 5 / 9
                elif f_unit == 'k':
                    v_c = value - 273.15

                if t_unit == 'c':
                    converted = v_c
                elif t_unit == 'f':
                    converted = v_c * 9 / 5 + 32
                elif t_unit == 'k':
                    converted = v_c + 273.15

                result = f"{round(converted, 2):g}"

        except ValueError:
            error = "Ошибка: введите корректное число"
        except Exception:
            error = "Ошибка: выберите правильные единицы для этой категории"

    return render_template('index.html', result=result, error=error, form_data=form_data)


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)