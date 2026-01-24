from tkinter import Tk
from tkinter import Menu , Button , Listbox
import app.window_manager as wm
import app.commands as cmd


# config main root
root = Tk()
root.title("SCC")
root.geometry('300x380')
root.resizable(False,False)
root.config(
    bg='black',
    # cursor='default',
)


# Menu 
main_menu = Menu(root)
root.config(menu=main_menu)

User_menu = Menu(main_menu,tearoff=False)
File_menu = Menu(main_menu,tearoff=False)
SC_menu = Menu(main_menu,tearoff=False)

main_menu.add_cascade(label="📁 File",menu=File_menu)
main_menu.add_cascade(label="👤 User",menu=User_menu)
main_menu.add_cascade(label="🔖 Social credit",menu=SC_menu)

File_menu.add_command(label="Format Database",command=cmd.db_format)
File_menu.add_command(label="Exit",command=root.destroy)

User_menu.add_command(label="New User",command=wm.open_add_user_window)
User_menu.add_command(label="Delete User",command=wm.open_delete_user_window)


SC_menu.add_command(label="➕ Increase SC",command=wm.open_increase_window)
SC_menu.add_command(label="➖ Reduce SC",command=wm.open_reduce_window)

board_lstbox = Listbox(root,width=25 , height=18)
board_lstbox.place(x=5 , y=7)
cmd.fill_list(board_lstbox)



refresh_btn = Button(root,text='Refresh',
                     bg='yellow',
                     command=lambda:cmd.fill_list(board_lstbox))
refresh_btn.place(x=215,y=9)


# run app
root.mainloop()