from tkinter import*
from tkinter import messagebox
from tkinter import ttk
import csv 


root=Tk()

root.title("Login form")
root.geometry("440x440+0+0")

def submit():
    global NAME
    global MOBILE_NO
    global EMAIL_ID
    global ADDRESS
    global ROOM_TYPE
    NAME=n.get()
    MOBILE_NO=m.get()
    ADDRESS=r.get()
    ROOM_TYPE=C.get()
    EMAIL_ID=e.get()
    
    if NAME and MOBILE_NO and ADDRESS and ROOM_TYPE and EMAIL_ID :
        if to.get()==1:
        
         table.insert("","end",values=(NAME,MOBILE_NO,EMAIL_ID,ADDRESS,ROOM_TYPE),tags=("POST_PAID"))
         table.tag_configure("POST_PAID",foreground="green")
         save(NAME,MOBILE_NO,EMAIL_ID,ADDRESS,ROOM_TYPE)

        else:
           table.insert("","end",values=(NAME,MOBILE_NO,EMAIL_ID,ADDRESS,ROOM_TYPE),tags=("Pre_PAID"))
           table.tag_configure("POST_PAID",foreground="red")
        

           save(NAME,MOBILE_NO,EMAIL_ID,ADDRESS,ROOM_TYPE)
        n.get()==""
        m.get()==""
        r.get()==""
        C.get()==""
        e.get()==""


   

def save(NAME,MOBILE_NO,EMAIL_ID,ADDRESS,ROOM_TYPE):
 with open("details.csv","a",newline="") as t:
     writer=csv.writer(t)
     writer.writerow([NAME,MOBILE_NO,EMAIL_ID,ADDRESS,ROOM_TYPE])


def load():
    global reader
    global table
    with open("details.csv","r",newline="") as t:
        reader=csv.reader(t)
        for row in reader:
         table.insert("","end",values=row)
    
def load1():
    global reader
    
    with open("details.csv","r",newline="") as t:
        reader=csv.reader(t)
        for row in reader:
         table1.insert("","end",values=row)
    
     


def delete():
   sel_row=table1.selection()
   if sel_row:
      table1.delete(sel_row)
      with open("details.csv","r",newline="") as t1:
         read=csv.reader(t1)
         for rows in read:
            if rows==sel_row:
               read.remove(rows)


  



def checkout():
    global table1
    co=Tk()
    co.title("CHECK OUT SYSTEM")
    co.geometry("900x450+0+0")
    Label(co,text="ADD  ANY  REQUIRED  DETAIL",bg="black",fg="gold",font="arial,45,bold").place(x=0,y=0,width=900,height=50)
    f7=LabelFrame(co,text="Check Out")
    f7.place(x=0,y=50,width=350,height=90)
    qaq=Label(f7,text="DETAIL:").grid(row=0,column=0)
    #en=Entry(f7).grid(row=0,column=1)
    bb=Button(f7,text="CHECKOUT",command=delete).grid(row=5,column=1)
    
    f8=LabelFrame(co,text="DETAIL TABLE")
    f8.place(x=350,y=50,width=500,height=350)
    column=("NAME","MOBILE_NO","EMAIL_ID","ADDRESS","ROOM_TYPE")
    table1=ttk.Treeview(f8,columns=column,show="headings")
    for col in column:
        table1.heading(col,text=col)
        table1.column(col,anchor="center",width="80")
        load1()
    
    table1.pack(fill=BOTH,expand=TRUE)


    




    co.mainloop()


def checkin():
    global n
    global m
    global r
    global C
    global e
    global table
    global to
    
    ci=Tk()
    ci.geometry("900x500+0+0")
    f4=LabelFrame(ci,text="Customer Details:")
    Label(ci,text="ADD CUSTOMER DETAILS",font="arial 20 bold",bg="black",fg="gold").place(x=0,y=20,width=900,height=50)
    
    Label(f4,text="NAME").grid(row=5,column=10 , pady=15)
    Label(f4,text="MOBILE NO.").grid(row=7,column=10,pady=15)
    Label(f4,text="EMAIL ID").grid(row=9,column=10,pady=15)
    Label(f4,text="ADDRESS").grid(row=11,column=10,pady=15)
    Label(f4,text="ROOM TYPE").grid(row=13,column=10,pady=15)
    namevalue=StringVar()
    statusvalue=StringVar()
    addressvalue=StringVar()
    dayvalue=StringVar()
    to=IntVar()
    c2value=IntVar()
    n=Entry(f4,textvariable=namevalue)
    n.grid(row=5,column=12,pady=15)
    m=Entry(f4,textvariable=addressvalue)
    m.grid(row=7,column=12,pady=15)
    e=Entry(f4,textvariable=statusvalue)
    e.grid(row=9,column=12,pady=15)
    r=Entry(f4,textvariable=dayvalue)
    r.grid(row=11,column=12,pady=15)
    C=ttk.Combobox(f4)
    C["value"]=("SINGLE-$100","DOUBLE-$300")
    C.grid(row=13,column=12)
    Button(f4,text="SUBMIT",command=submit).grid(row=17,column=12)
    ds=Checkbutton(f4,text="PRE-PAID",variable=to)
    ds.grid(row=15,column=12)
    f4.place(x=0,y=70,width=350,height=350)
    
    
    f5=LabelFrame(ci,text="Details")
   
    f5.place(x=350,y=70,width=550,height=350)
    NAME=n.get()
    MOBILE_NO=m.get()
    EMAIL_ID=e.get()
    ADDRESS=r.get()
    ROOM_TYPE=C.get()
    column=("NAME","MOBILE_NO","EMAIL_ID","ADDRESS","ROOM_TYPE")
    table=ttk.Treeview(f5,columns=column,show="headings")
    for col in column:
        table.heading(col,text=col)
        table.column(col,anchor="center",width="80")
    
    scrollbar = ttk.Scrollbar(f5, orient="vertical", command=table.yview)
    table.configure(yscroll=scrollbar.set)
    scrollbar.pack(side="right", fill="y")

    table.pack(fill="both", expand=True)
    Button(f4,text="LOAD DETAILS",command=load).grid(row=19,column=12)
    #Button(f4,text="RESET",command=reset).grid(row=19,column=14)

    
    
    ci.mainloop()




def login():
    username = "awanee"
    password = "123456"
    if username_entry.get()==username and password_entry.get()==password:
        messagebox.showinfo(title="Login Success", message="You successfully logged in.")
        w=Tk()
        w.geometry("440x440+0+0")
        
        w.title("MAIN")
        f2=LabelFrame(w,text="MENU")
        lbl=Label(f2,text="HOTEL MANAGEMENT SYSTEM",font="arial 20 bold",bg="black",fg="gold")
        lbl.pack()
        Button(f2,text="CHECK IN",padx=35,pady=20,command=checkin).pack()
        Button(f2,text="CHECK OUT",command=checkout,padx=30,pady=20).pack()
        Button(f2,text="ROOM INFO",padx=30,pady=20).pack()
        Button(f2,text="CLOSE",padx=45,pady=20,command=quit).pack()
        
        f2.pack()
       


        w.mainloop()
    else:
        messagebox.showerror(title="Error", message="Invalid login.")

f=Frame(root)

login_label = Label(f, text="Login", bg='#333333', fg="gold", font=("Arial", 30))
username_label = Label(
    f, text="Username", bg='#333333', fg="#FFFFFF", font=("Arial", 16))
username_entry = Entry(f, font=("Arial", 16))
password_entry = Entry(f, show="*", font=("Arial", 16))
password_label = Label(
    f, text="Password", bg='#333333', fg="#FFFFFF", font=("Arial", 16))
login_button = Button(
    f, text="Login", bg="#FF3399", fg="#FFFFFF", font=("Arial", 16), command=login)

# Placing widgets on the screen
login_label.grid(row=0, column=0, columnspan=2, sticky="news", pady=40)
username_label.grid(row=1, column=0)
username_entry.grid(row=1, column=1, pady=20)
password_label.grid(row=2, column=0)
password_entry.grid(row=2, column=1, pady=20)
login_button.grid(row=3, column=0, columnspan=2, pady=30)

f.pack()

root.mainloop()
