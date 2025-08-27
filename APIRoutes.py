from flask import Blueprint

API = Blueprint('API',__name__,url_prefix='/API')

@API.route('/view rooms')
def view_rooms():
    return [1,2,3,4]