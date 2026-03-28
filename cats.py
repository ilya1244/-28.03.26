from flask import Blueprint, render_template

# Исправлено: убрал name=, оставил правильный синтаксис
cats_bp = Blueprint('cats_bp', __name__)

@cats_bp.route('/', methods=['GET'])
def cats():
    return render_template('Main.html')

@cats_bp.route('/cat')
def cat():
    return "Порода"

# Исправлено: путь должен соответствовать функции (meow, а не mycats)
@cats_bp.route('/cat/meow', methods=['GET'])
def cat_meow():
    return "Уход"
