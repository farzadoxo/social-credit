from .database import cursor as cur , connection as conn
from random import randint


def get_user(username:str):
    cur.execute(f"""
                        SELECT id , username , sc FROM main WHERE username = '{username}'
                    """)
    user = cur.fetchone()
    return user

def add_user(username:str):
    guid = randint(2342123123,9089817239871)
    cur.execute(f"""
                        INSERT INTO main (id,username,sc) VALUES ({guid},'{username}' , 100)
                    """)
    conn.commit()


def delete_user(username:str):
    cur.execute(f"""
                        DELETE FROM main WHERE username = '{username}'   
                    """)
    conn.commit()


def increase_sc(username:str,value:int):
    cur.execute("""
                        SELECT username , sc FROM main
                    """)
    user = cur.fetchone()

    cur.execute(f"""
                        UPDATE main SET sc = {user[1] + value} WHERE username = '{username}'
                    """)
    conn.commit()  


def reduce_sc(username:str,value:int):
    cur.execute("""
                        SELECT username , sc FROM main
                    """)
    user = cur.fetchone()

    cur.execute(f"""
                        UPDATE main SET sc = {user[1] - value} WHERE username = '{username}'
                    """)
    conn.commit()  


def db_format():
    cur.execute("""
                        DELETE FROM main
                    """)
    conn.commit()




def get_all():
    cur.execute("""
                        SELECT username , sc FROM main
                    """)
    user = cur.fetchall()
    return user