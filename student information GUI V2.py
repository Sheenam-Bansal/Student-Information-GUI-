from tkinter import *
from tkinter import messagebox
window = Tk()
window.title("🎓Student Information System")
window.config(bg="#CFEFFF") 
window.geometry("700x1000")
window.minsize(700,850)
window.resizable(True,True)
heading = Label(
    window,
    text = "🎓 STUDENT INFORMATION SYSTEM",
    font=("Arial",20,"bold"),
    bg="#CFEFFF",
    fg="#003366" 
) 
heading.pack(pady=15)
seperator = "---------------------------------------------------\n"
def hello() :
    name = entry_name.get()
    age = entry_age.get()
    selected_gender = gender.get()
    if name == "" or age == "" or selected_gender == "" :
        messagebox.showwarning("Warning","Please fill all details !")
        return
    elif not age.isdigit() :
        messagebox.showerror("Error","Age must be a number")
        return
    else :
        if int(age)<18 :
            message=("📚 You are a school student.\n"
            "🌱 Keep learning.\n"
            "Every big dream starts with small steps .\n"
            "✨ Believe in yourself!")
        elif int(age)==18 :
            message=("🎉Welcome to adulthood !\n"
            "🚀A new journey begins today .\n"
            "✨Chase your dreams with confidence !")
        elif int(age)>18 :
            message=("🎓You are eligible for college.\n"
            "💡Keep growing and never stop learning.\n"
            "🚀Best of luck for your future !")
        label.config(text="---------------------------------------------\n"
                            "✨STUDENT INFORMATION✨\n"
                            "----------------------------------------------\n"
                            f"Name   : {name}\n"
                            f"Age    :{age}\n"
                            f"Gender :{selected_gender}\n\n"
                            f"{message}",
                            font=("Arial",12,"bold") 
                            )
        with open("students.txt","a") as file:
            file.write(f"Name : {name}\n")
            file.write(f"Age : {age}\n")
            file.write(f"Gender: {selected_gender}\n")
            file.write(seperator)

def remove() :
    entry_name.delete(0, END)
    entry_age.delete(0, END)
    gender.set("")
    label.config(text="")
def delete_student() :
    name = entry_name.get().strip()
    if name == "" :
        messagebox.showwarning("Warning","Enter student name to delete! ") 
        return
    try :
        with open("students.txt","r") as file :
            records = file.read().split(seperator)
        new_records = []
        found = False
        for record in records :
            if f"Name : {name}" not in record :
                new_records.append(record) 
            else :
                found = True
        with open("students.txt","w") as file :
            for record in new_records :
                if record.strip() :
                    file.write(record.strip()+"\n")
                    file.write(seperator)
        if found:
                remove()
                messagebox.showinfo("Deleted","Student deleted successfully!")
        else :
                messagebox.showerror("Not Found","Student not found!")
    except FileNotFoundError :
        messagebox.showerror("Error","students.txt not found!")



 
instruction_name = Label(window,text="Full Name",bg="#CFEFFF",fg="#333333",width=30,font=("Arial",11,"bold"))
instruction_name.pack()
entry_name = Entry(window,font=("Arial",15))
entry_name.pack(pady=8)
relief="solid"
bd=2
instruction_age = Label(window,text="🎂 Age",bg="#CFEFFF",fg="#333333",width=30,font=("Arial",11,"bold"))
instruction_age.pack()
entry_age = Entry(window,font=("Arial",15))
entry_age.pack(pady=8)
relief="groove"
bd=2 
padx=15
pady=10
instruction_gender = Label(window,text=" Gender",bg="#CFEFFF",fg="#333333",font=("Arial",11,"bold"))
instruction_gender.pack(pady=(5,3))
gender_frame = Frame(window,bg="#EAF6FF")
gender_frame.pack()
gender = StringVar()
male = Radiobutton(gender_frame,text="Male",variable=gender,value="Male")
male.pack(anchor="w")
female = Radiobutton(gender_frame,text="Female",variable=gender,value="Female")
female.pack(anchor="w")
other = Radiobutton(gender_frame,text="Other",variable=gender,value="Other")
other.pack(anchor="w")
button_submit = Button(window,text="Submit",command=hello,bg="#007ACC",fg="white",font=("Arial",12,"bold"),width=15)
button_submit.pack(pady=5)
button_clear = Button(window,text="Clear",command=remove,bg="#E74C3C",fg="white",font=("Arial",12,"bold"),width=15)
button_clear.pack(pady=5)
button_delete = Button(window,text="Delete",command = delete_student,bg="#8E44AD",fg="white",font=("Arial",12,"bold"),width=15)
button_delete.pack(pady=5)
footer = Label(
    window,
    text="Developed by Sheenam Bansal ❤",
    font=("Arial",10,"italic"),
    bg="#CFEFFF",
    fg="gray"
)
footer.pack(side=BOTTOM,fill=X,pady=10)
label = Label(
    window,
    text="",
    font=("Arial",12,"bold"),
    bg="#EAF6FF",
    fg="#1E3A8A",
    justify="left",
    anchor="w",
    wraplength=600,
    relief="groove",
    bd=2,
    padx=15,
    pady=10
)
label.pack(pady=(10,10),fill="x",padx=20)
window.mainloop()