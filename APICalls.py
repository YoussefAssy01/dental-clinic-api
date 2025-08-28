from urllib.parse import to_bytes

import requests

class APICall:

    @staticmethod
    def view_apps(aid=None,pid=None,did=None,date=None):
        pars = ""
        if aid:
            pars+=f'aid={aid}&'
        if pid:
            pars+=f'pid={pid}&'
        if did:
            pars+=f'did={did}&'
        if date:
            pars+=f'date={date}&'

        response = requests.get(f'http://localhost:5000/API/view%20appointment?'+pars)
        return response.json()

    @staticmethod
    def del_app(id):
        data = {"id":id}
        response = requests.delete(url='http://localhost:5000/API/delete appointment',json=data)

        return response.json()

    @staticmethod
    def book_app(start_date,duration_min,eid,rid,pid,did):
        data = {"start_date":start_date,
                "duration_min":duration_min,
                "eid":eid,
                "rid":rid,
                "pid":pid,
                "did":did}
        response = requests.post(url='http://localhost:5000/API/book appointment',json=data)

        return response.json()

    @staticmethod
    def add_pat(id,name):
        data = {"id":id,
                "name":name}
        response = requests.post(url='http://localhost:5000/API/add patient',json=data)

        return response.json()

    @staticmethod
    def view_pat(id=None):
        pars = ""
        if id:
            pars+= f'pid={id}&'

        response = requests.get(f'http://localhost:5000/API/view%20patient?'+pars)
        return response.json()

    @staticmethod
    def view_rooms():

        response = requests.get(f'http://localhost:5000/API/view%20rooms?')
        return response.json()

    @staticmethod
    def view_doc(id=None):
        pars = ""
        if id:
            pars += f'id={id}'
        print(pars)
        response = requests.get(f'http://localhost:5000/API/view%20doctor?{pars}')
        return response.json()

    @staticmethod
    def login(id,hashedass):
        data = {"id":id,
                "hashedpassed":hashedass}
        response = requests.post(url='http://localhost:5000/API/login',json=data)

        return response.json()

test=APICall()
print(test.view_apps())