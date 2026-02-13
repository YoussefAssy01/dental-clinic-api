import pyodbc, os
from dotenv import load_dotenv


class DbHandler:

    def __init__(self):
        self.conn, self.cursor = None,None
        load_dotenv()

    def open_conn(self):
        self.conn = pyodbc.connect(f'DRIVER={os.getenv('Driver')};'
                              f'SERVER={os.getenv('Server')};'
                              f'DATABASE={os.getenv('Database')};'
                              f'UID={os.getenv('Uid')};'
                              f'PWD={os.getenv('Pwd')};')
        self.cursor = self.conn.cursor()

    def close_conn(self):
        self.cursor.close()
        self.conn.close()

    def book_app(self,start_date,duration_min,eid,rid,pid,did):
        self.open_conn()
        self.cursor.execute('Denta.book_app ?,?,?,?,?,?',(start_date,duration_min,eid,rid,pid,did))
        response=self.cursor.fetchall()
        self.conn.commit()
        self.close_conn()
        return response

    def del_app(self,id):
        self.open_conn()
        self.cursor.execute('Denta.delapp ?',(id,))
        response = self.cursor.fetchall()
        self.conn.commit()
        self.close_conn()
        return response

    def view_app(self,aid=None,pid=None,did=None,date=None):
        self.open_conn()
        self.cursor.execute('Denta.viewapp ?,?,?,?',(aid,pid,did,date))
        response=self.cursor.fetchall()
        self.close_conn()
        return response

    def add_pat(self,id,name):
        self.open_conn()
        self.cursor.execute('Denta.add_pat ?,?',(id,name))
        response = self.cursor.fetchall()
        self.conn.commit()
        self.close_conn()
        return response

    def view_pat(self,id=None):
        self.open_conn()
        self.cursor.execute('Denta.view_pat ?',(id))
        response=self.cursor.fetchall()
        self.close_conn()
        return response

    def view_rooms(self):
        self.open_conn()
        self.cursor.execute('Denta.view_rooms')
        response=self.cursor.fetchall()
        self.close_conn()
        return response

    def view_doc(self,id=None):
        self.open_conn()
        self.cursor.execute('Denta.view_doc ?',(id))
        response=self.cursor.fetchall()
        self.close_conn()
        return response

    def login(self,id):
        self.open_conn()
        self.cursor.execute('Denta.get_hash ?',(id))
        response=self.cursor.fetchall()
        print(response)
        self.close_conn()
        return response

    def change_pass(self,id,hashed_pass_new):
        self.open_conn()
        self.cursor.execute('Denta.change_pass ?,?',(id,hashed_pass_new))
        response = self.cursor.fetchall()
        self.conn.commit()
        self.close_conn()
        return response

    def rem_room(self,id):
        self.open_conn()
        self.cursor.execute('Denta.rem_room ?',(id,))
        response = self.cursor.fetchall()
        self.conn.commit()
        self.close_conn()
        return response

    def add_room(self,id):
        self.open_conn()
        self.cursor.execute('Denta.add_room ?',(id,))
        response = self.cursor.fetchall()
        self.conn.commit()
        self.close_conn()
        return response

    def rem_doc(self,id):
        self.open_conn()
        self.cursor.execute('Denta.rem_doc ?',(id,))
        response = self.cursor.fetchall()
        self.conn.commit()
        self.close_conn()
        return response

    def add_doc(self,id,name):
        self.open_conn()
        self.cursor.execute('Denta.add_doc ?,?',(id,name))
        response = self.cursor.fetchall()
        self.conn.commit()
        self.close_conn()
        return response

    def view_clerk(self,id=None):
        self.open_conn()
        self.cursor.execute('Denta.view_clerks ?',(id))
        response=self.cursor.fetchall()
        self.close_conn()
        return response

    def add_clerk(self,id,name,hashed_pass):
        self.open_conn()
        self.cursor.execute('{Call Denta.add_clerk (?,?,?)}',(id,name,hashed_pass))
        response = self.cursor.fetchall()
        self.conn.commit()
        self.close_conn()
        return response

    def rem_clerk(self,id):
        self.open_conn()
        self.cursor.execute('Denta.rem_clerk ?',(id,))
        response = self.cursor.fetchall()
        self.conn.commit()
        self.close_conn()
        return response










