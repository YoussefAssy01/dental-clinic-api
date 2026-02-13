from flask import Blueprint, request, jsonify
from urllib3.util.util import to_bytes
import bcrypt
from DBHandler import DbHandler

db = DbHandler()

API = Blueprint('API', __name__, url_prefix='/API')


@API.route('/book appointment', methods=['POST'])
def book_app():
    data = request.get_json()
    start_date = data.get('start_date')
    duration_min = data.get('duration_min')
    eid = data.get('eid')
    rid = data.get('rid')
    pid = data.get('pid')
    did = data.get('did')

    rows = db.book_app(start_date, duration_min, eid, rid, pid, did)
    print()
    return {'flag': rows[0].flag}


@API.route('/delete appointment', methods=['DELETE'])
def del_app():
    data = request.get_json()
    id = data.get('id')
    rows = db.del_app(id)

    return {"flag": rows[0].flag}


@API.route('/view appointment', methods=['GET'])
def view_app():
    data = request.args
    rows = db.view_app(data.get('aid'), data.get('pid'), data.get('did'), data.get('date'))
    rst_lst = []
    for row in rows:
        rst_lst.append({"aid": row.aid,
                        "astart_date": row.astart_date,
                        "duration_minutes": row.duration_minutes,
                        "eid": row.eid,
                        "rid": row.rid,
                        "pid": row.pid,
                        "did": row.did
                        })

    return jsonify(rst_lst)


@API.route('/add patient', methods=["POST"])
def add_pat():
    data = request.get_json()
    rows = db.add_pat(data.get('id'), data.get('name'))
    return {"flag": rows[0].flag}


@API.route('/view patient', methods=['GET'])
def view_pat():
    data = request.args
    rows = db.view_pat(data.get('pid'))
    rst_lst = []
    for row in rows:
        rst_lst.append({"pid": row.pid,
                        "name": row.name
                        })
    return jsonify(rst_lst)


@API.route('/view rooms', methods=['GET'])
def view_rooms():
    rows = db.view_rooms()
    rst_lst = []
    for row in rows:
        rst_lst.append({"rid": row.rid,
                        })
    return jsonify(rst_lst)


@API.route('/view doctor', methods=['GET'])
def view_doc():
    data = request.args
    rows = db.view_doc(data.get('id'))
    rst_lst = []
    for row in rows:
        rst_lst.append({"pid": row.pid,
                        "name": row.name
                        })
    return jsonify(rst_lst)


@API.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    pswd = data.get('password').encode('utf-8')
    stored = db.login(data.get('id'))[0][0]

    print(type(pswd), type(stored))

    if bcrypt.checkpw(pswd, stored):
        return {'flag': "success"}
    else:
        return {'flag': "failed"}


@API.route('/change password', methods=['PATCH'])
def change_pass():
    data = request.get_json()
    rows = db.change_pass(data.get('id'), data.get('hashed_pass_new'))
    return {"flag": rows[0].flag}


@API.route('/remove room', methods=['DELETE'])
def rem_room():
    data = request.get_json()
    rows = db.rem_room(data.get('id'))
    return {"flag": rows[0].flag}


@API.route('/add room', methods=['POST'])
def add_room():
    data = request.get_json()
    rows = db.add_room(data.get('id'))
    return {"flag": rows[0].flag}


@API.route('/remove doctor', methods=['DELETE'])
def rem_doc():
    data = request.get_json()
    rows = db.rem_doc(data.get('id'))
    return {"flag": rows[0].flag}


@API.route('/add doctor', methods=['POST'])
def add_doc():
    data = request.get_json()
    rows = db.add_doc(data.get('id'), data.get('name'))
    return {"flag": rows[0].flag}


@API.route('/view clerk', methods=['GET'])
def view_clerk():
    data = request.args
    rows = db.view_clerk(data.get('id'))
    rst_lst = []
    for row in rows:
        rst_lst.append({"cid": row.eid,
                        "name": row.name
                        })
    return jsonify(rst_lst)


@API.route('/add clerk', methods=['POST'])
def add_clerk():
    data = request.get_json()
    pswd = data.get('password').encode('utf-8')
    hashed = bcrypt.hashpw(pswd, bcrypt.gensalt())
    print(type(hashed))
    rows = db.add_clerk(data.get('id'), data.get('name'), hashed)
    return {"flag": rows[0].flag}


@API.route('/remove clerk', methods=['DELETE'])
def rem_clerk():
    data = request.get_json()
    rows = db.rem_clerk(data.get('id'))
    return {"flag": rows[0].flag}
