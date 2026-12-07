from flask import Flask, render_template, request
import os

app = Flask(__name__, template_folder='.')


UNITS = {
    'length': {
        'mm': ('Миллиметр', 0.001),
        'cm': ('Сантиметр', 0.01),
        'm': ('Метр', 1.0),
        'km': ('Километр', 1000.0),
        'inch': ('Дюйм', 0.0254),
        'ft': ('Фут', 0.3048),
        'mile': ('Миля', 1609.344),
    },
    'mass': {
        'mg': ('Миллиграмм', 0.000001),
        'g': ('Грамм', 0.001),
        'kg': ('Килограмм', 1.0),
        't': ('Тонна', 1000.0),
        'lb': ('Фунт', 0.453592),
        'oz': ('Унция', 0.0283495),
    },
    'temperature': {
        'c': ('Цельсий', 0),
        'f': ('Фаренгейт', 0),
        'k': ('Кельвин', 0),
    },
}

CATEGORY_NAMES = {
    'length': 'Длина',
    'mass': 'Масса',
    'temperature': 'Температура',
}


def convert_temperature(value, from_code, to_code):
    """Конвертация температуры через Цельсий."""
    if from_code == 'c':
        celsius = value
    elif from_code == 'f':
        celsius = (value - 32) * 5 / 9
    else:  # k
        celsius = value - 273.15

    if to_code == 'c':
        return celsius
    elif to_code == 'f':
        return celsius * 9 / 5 + 32
    else:  # k
        return celsius + 273.15


def convert(value, category, from_code, to_code):
    """Универсальная конвертация."""
    if category == 'temperature':
        return convert_temperature(value, from_code, to_code)

    # Линейные: значение * коэффициент_из / коэффициент_в
    from_factor = UNITS[category][from_code][1]
    to_factor = UNITS[category][to_code][1]
    return value * from_factor / to_factor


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
        form_data = {
            'category': request.form.get('category', 'length'),
            'value': request.form.get('value', ''),
            'from_unit': request.form.get('from_unit', ''),
            'to_unit': request.form.get('to_unit', ''),
        }
        try:
            value = float(form_data['value'])
            converted = convert(
                value,
                form_data['category'],
                form_data['from_unit'],
                form_data['to_unit'],
            )
            result = f"{round(converted, 6):g}"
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
        category_names=CATEGORY_NAMES,
    )


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)