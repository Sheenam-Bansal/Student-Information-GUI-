from tkinter import *
from tkinter import messagebox
window = Tk()
window.title("🎓Student Information System")
window.config(bg="#CFEFFF") 
window.geometry("700x650")
heading = Label(
    window,
    text = "🎓 STUDENT INFORMATION SYSTEM",
    font=("Arial",20,"bold"),
    bg="#CFEFFF",
    fg="#003366"
) 
heading.pack(pady=15)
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
        label.config(text="========================================\n"
                            "✨STUDENT INFORMATION✨\n"
                            "==========================================\n"
                            f"Name   : {name}\n"
                            f"Age    :{age}\n"
                            f"Gender :{selected_gender}\n\n"
                            f"{message}",
                            font=("Arial",12,"bold") 
                            )
def remove() :
    entry_name.delete(0, END)
    entry_age.delete(0, END)
    gender.set("")
    label.config(text="") 
instruction_name = Label(window,text="Full Name",bg="#CFEFFF",fg="#333333",width=30,font=("Arial",11,"bold"))
instruction_name.pack()
entry_name = Entry(window,font=("Arial",15))
entry_name.pack(pady=20)
relief="solid"
bd=2
instruction_age = Label(window,text="🎂 Age",bg="#CFEFFF",fg="#333333",width=30,font=("Arial",11,"bold"))
instruction_age.pack()
entry_age = Entry(window,font=("Arial",15))
entry_age.pack(pady=20)
relief="groove"
bd=2
padx=15
pady=10
instuction_gender = Label(window,text=" Gender",bg="#CFEFFF",fg="#333333",font=("Arial",11,"bold"))
instuction_gender.pack(pady=(10,5))
gender_frame = Frame(window,bg="#EAF6FF")
gender_frame.pack()
gender = StringVar()
male = Radiobutton(gender_frame,text="Male",variable=gender,value="Male")
male.pack(anchor="w")
female = Radiobutton(gender_frame,text="Female",variable=gender,value="Female")
female.pack(anchor="w")
other = Radiobutton(gender_frame,text="Other",variable=gender,value="Other")
other.pack(anchor="w")
button_submit = Button(window,text="Submit",command=hello,bg="#007ACC",fg="white",font=("Arial",12,"bold"),width=12)
button_submit.pack(pady=5)
button_clear = Button(window,text="Clear",command=remove,bg="#E74C3C",fg="white",font=("Arial",12,"bold"),width=12)
button_clear.pack(pady=(5,15))
footer = Label(
    window,
    text="Developed by Sheenam Bansal ❤",
    font=("Arial",10,"italic"),
    bg="#CFEFFF",
    fg="gray"
)
footer.pack(side=BOTTOM,pady=5)
label = Label(
    window,
    text="",
    font=("Arial",12,"bold"),
    bg="#EAF6FF",
    fg="#1E3A8A",
    justify="center"
    )
label.pack(pady=20)
window.mainloop()