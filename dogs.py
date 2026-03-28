from flask import Blueprint

dogs_bp = Blueprint('dogs_bp', __name__)

@dogs_bp.route('/dogs/')
def dogs():
    return "Породы"

@dogs_bp.route('/dogs/av')
def dogs_av():
    return "Дрессировка"