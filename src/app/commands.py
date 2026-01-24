import db.orm as orm
from db.database import cursor as cur , connection as conn
from tkinter import messagebox , Tk , Listbox



def increase_sc(window:Tk,username:str,value:int):
    

    if orm.get_user(username=username):
        orm.increase_sc(username=username,value=int(value))
        window.destroy()
        messagebox.showinfo('info',f"{value} social credit added to {username}!")

    else:
        messagebox.showerror('error',"User not found!")
        


def reduce_sc(window:Tk,username:str,value:int):
    

    if orm.get_user(username=username):
        orm.reduce_sc(username=username,value=int(value))
        window.destroy()
        messagebox.showinfo('info',f"{value} social credit lost from {username}!")

    else:
        messagebox.showerror('error',"User not found!")



def add_user(window:Tk,username:str):
    

    
    if orm.get_user(username=username) == None:
        orm.add_user(username=username)
        window.destroy()
        messagebox.showinfo('info',"User Adder successfully!")
        
    else:
        messagebox.showerror("error","Username is already taken")



def delete_user(window:Tk,username:str):
    

    
    if orm.get_user(username=username):
        orm.delete_user(username=username)
        window.destroy()
        messagebox.showinfo('warning',"User deleted successfully")
        
    else:
        messagebox.showerror('error',"This user doesn't exists!")



def db_format():
    messagebox.askyesno(icon='warning',message="Are you sure?")
    

    orm.db_format()



def fill_list(lstbox:Listbox):
    

    all = orm.get_all()
    lstbox.delete(0,'end')
    lstbox.insert('end',f'Name{' '*35}SC')
    lstbox.insert('end',f'{'-'*45}')
    if all != None:
        for i in all:
            lstbox.insert('end',f"{i[0]} ----------------------> {i[1]}")
    else:
        pass