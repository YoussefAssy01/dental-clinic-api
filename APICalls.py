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
        response = requests.get(f'http://localhost:5000/API/view%20doctor?{pars}')
        return response.json()

    @staticmethod
    def login(id,hashedass):
        data = {"id":id,
                "hashedpassed":hashedass}
        response = requests.post(url='http://localhost:5000/API/login',json=data)

        return response.json()

    @staticmethod
    def change_pass(id,hashed_pass_new):
        data = {"id":id,
                'hashed_pass_new':hashed_pass_new}
        response = requests.patch(url='http://localhost:5000/API/change password',json=data)

        return response.json()

    @staticmethod
    def rem_room(id):
        data = {"id":id}
        response = requests.delete(url='http://localhost:5000/API/remove room',json=data)
        return response.json()

    @staticmethod
    def add_room(id):
        data = {"id":id}
        response = requests.post(url='http://localhost:5000/API/add room', json=data)
        return response.json()

    @staticmethod
    def rem_doc(id):
        data = {"id":id}
        response = requests.delete(url='http://localhost:5000/API/remove doctor',json=data)
        return response.json()

    @staticmethod
    def add_doc(id,name):
        data = {"id": id,
                'name':name}
        response = requests.post(url='http://localhost:5000/API/add doctor', json=data)
        return response.json()

    @staticmethod
    def view_clerk(id = None):
        pars = ""
        if id:
            pars += f'id={id}'
        response = requests.get(f'http://localhost:5000/API/view clerk?{pars}')
        return response.json()

    @staticmethod
    def add_clerk(id,name,hashedpswd):
        data = {"id": id,
                'name':name,
                'hashed_pass':hashedpswd}
        response = requests.post(url='http://localhost:5000/API/add clerk', json=data)
        return response.json()

    @staticmethod
    def rem_clerk(id):
        data = {"id":id}
        response = requests.delete(url='http://localhost:5000/API/remove clerk',json=data)
        return response.json()



test=APICall()
print(test.rem_clerk(11))