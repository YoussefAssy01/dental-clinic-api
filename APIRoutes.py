from flask import Blueprint,request
from DBHandler import DbHandler

db=DbHandler()

API = Blueprint('API',__name__,url_prefix='/API')

@API.route('/book appointment',methods=['POST'])
def book_app():
    data= request.get_json()
    start_date=data.get('start_date')
    duration_min = data.get('duration_min')
    eid = data.get('eid')
    rid = data.get('rid')
    pid = data.get('pid')
    did = data.get('did')
    return db.book_app(start_date,duration_min,eid,rid,pid,did)

@API.route('/delete appointment',methods=['DELETE'])
def del_app():
    data= request.get_json()
    id=data.get('id')
    return db.del_app(id)

@API.route('/view appointment',methods=['GET'])
def view_app():
    data= request.args
    return db.view_app(data.get('aid'),data.get('pid'),data.get('did'),data.get('date'))

@API.route('/add patient',methods=["POST"])
def add_pat():
    data = request.get_json()
    return db.add_pat(data.get('id'),data.get('name'))

@API.route('/view patient',methods=['GET'])
def view_pat():
    data = request.args
    return db.view_pat(data.get('id'))

@API.route('/view rooms',methods=['GET'])
def view_rooms():
    return db.view_rooms()

@API.route('/view doctor',methods=['GET'])
def view_doc():
    data = request.args
    return db.view_doc(data.get('id'))

@API.route('/login',methods=['POST'])
def login():
    data = request.get_json()
    return db.login(data.get('id'),data.get('hashedpass'))

@API.route('/change password',methods=['UPDATE'])
def change_pass():
    data=request.get_json()
    return db.change_pass(data.get('id'),data.get('hashed_pass_new'))

@API.route('/remove room',methods=['DELETE'])
def rem_room():
    data = request.get_json()
    return db.rem_room(data.get('id'))

@API.route('/add room',methods=['POST'])
def add_room():
    data = request.get_json()
    return db.add_room(data.get('id'))

@API.route('/remove doctor',methods=['DELETE'])
def rem_doc():
    data = request.get_json()
    return db.rem_doc(data.get('id'))

@API.route('/add doctor',methods=['POST'])
def add_doc():
    data = request.get_json()
    return db.add_doc(data.get('id'),data.get('name'))

@API.route('/view clerk',methods=['GET'])
def view_clerk():
    data = request.args
    return db.view_clerk(data.get('id'))

@API.route('/add clerk',methods=['POST'])
def add_clerk():
    data = request.get_json()
    return db.add_clerk(data.get('id'),data.get('name'),data.get('hashed_pass'))

@API.route('/remove clerk',methods=['DELETE'])
def rem_clerk():
    data = request.get_json()
    return db.rem_clerk(data.get('id'))



