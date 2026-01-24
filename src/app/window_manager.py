import app.commands as cmd
from tkinter import Tk , Label , Entry , Button , Spinbox



def open_increase_window():
    # window config
    increase_window = Tk()
    increase_window.geometry('230x200')
    increase_window.title("➕")
    increase_window.resizable(0,0)
    increase_window.config()


    username_lbl = Label(increase_window,text="Username:")
    username_entry = Entry(increase_window,width=15)

    value_lbl = Label(increase_window,text="Value:")
    value_sb = Spinbox(increase_window,width=10,from_=1,to=50)

    submit_btn = Button(increase_window,
                        text="Increase",
                        width=10,height=2,
                        command=lambda:cmd.increase_sc(increase_window,username=username_entry.get(),value=value_sb.get()))


    # Locating
    username_lbl.place(x=5,y=5)
    username_entry.place(x=80,y=5)
    value_lbl.place(x=5,y=30)
    value_sb.place(x=50,y=30)
    submit_btn.place(x=50,y=70)




def open_reduce_window():
    # window config
    reduce_window = Tk()
    reduce_window.geometry('230x200')
    reduce_window.title("+")
    reduce_window.resizable(0,0)
    reduce_window.config()


    username_lbl = Label(reduce_window,text="Username:")
    username_entry = Entry(reduce_window,width=15)

    value_lbl = Label(reduce_window,text="Value:")
    value_sb = Spinbox(reduce_window,width=10,from_=1,to=50)

    submit_btn = Button(reduce_window,
                        text="Reduce",
                        width=10,height=2,
                        command=lambda:cmd.reduce_sc(reduce_window,username=username_entry.get(),value=value_sb.get()))


    # Locating
    username_lbl.place(x=5,y=5)
    username_entry.place(x=80,y=5)
    value_lbl.place(x=5,y=30)
    value_sb.place(x=50,y=30)
    submit_btn.place(x=50,y=70)




def open_add_user_window():
    # window config
    add_user_window = Tk()
    add_user_window.geometry('230x200')
    add_user_window.title("+")
    add_user_window.resizable(0,0)
    add_user_window.config()


    username_lbl = Label(add_user_window,text="Username:")
    username_entry = Entry(add_user_window,width=15)


    submit_btn = Button(add_user_window,
                        text="Signup",
                        width=10,height=2,
                        command=lambda:cmd.add_user(add_user_window,username=username_entry.get()))


    # Locating
    username_lbl.place(x=5,y=5)
    username_entry.place(x=80,y=5)
    submit_btn.place(x=50,y=70)






def open_delete_user_window():
    # window config
    delete_user_window = Tk()
    delete_user_window.geometry('230x200')
    delete_user_window.title("+")
    delete_user_window.resizable(0,0)
    delete_user_window.config()


    username_lbl = Label(delete_user_window,text="Username:")
    username_entry = Entry(delete_user_window,width=15)


    submit_btn = Button(delete_user_window,
                        text="Delete",
                        width=10,height=2,
                        command=lambda:cmd.delete_user(delete_user_window,username=username_entry.get()))


    # Locating
    username_lbl.place(x=5,y=5)
    username_entry.place(x=80,y=5)
    submit_btn.place(x=50,y=70)