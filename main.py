import tkinter as tk
from tkinter import ttk

class App:
    def __init__(self,root):
        self.root=root; root.title("Form Error Location Switcher"); root.geometry("760x590")
        self.mode=tk.StringVar(value="Inline")
        ttk.Label(root,text="Form Error Location Switcher",font=("Segoe UI",19,"bold")).pack(anchor="w",padx=20,pady=16)
        modes=ttk.LabelFrame(root,text="Error display mode",padding=10); modes.pack(fill="x",padx=20,pady=8)
        ttk.Radiobutton(modes,text="Inline messages",variable=self.mode,value="Inline",command=self.validate).pack(side="left")
        ttk.Radiobutton(modes,text="Summary message",variable=self.mode,value="Summary",command=self.validate).pack(side="left",padx=18)
        self.form=ttk.LabelFrame(root,text="Sample registration form",padding=18); self.form.pack(fill="x",padx=20,pady=12)
        self.fields={}
        for label in ["Full name","Email address","Age"]:
            row=ttk.Frame(self.form); row.pack(fill="x",pady=7)
            ttk.Label(row,text=label,width=18).pack(side="left")
            ent=ttk.Entry(row); ent.pack(side="left",fill="x",expand=True)
            err=ttk.Label(row,text="",foreground="#b42318",width=30); err.pack(side="left",padx=8)
            self.fields[label]=(ent,err)
        ttk.Button(root,text="Validate form",command=self.validate).pack(anchor="w",padx=20)
        self.preview=ttk.LabelFrame(root,text="Validation preview",padding=14); self.preview.pack(fill="both",expand=True,padx=20,pady=12)
        self.output=tk.Text(self.preview,height=7,wrap="word",state="disabled"); self.output.pack(fill="both",expand=True)
        self.validate()
    def validate(self):
        errors=[]
        for label,(entry,err) in self.fields.items():
            value=entry.get().strip(); problem=""
            if not value: problem=f"{label} is required."
            elif label=="Email address" and "@" not in value: problem="Enter a valid email address."
            elif label=="Age" and (not value.isdigit() or not 1<=int(value)<=120): problem="Enter an age from 1 to 120."
            if problem: errors.append((label,problem))
            err.config(text=problem if self.mode.get()=="Inline" else "")
        self.output.config(state="normal"); self.output.delete("1.0","end")
        if self.mode.get()=="Summary":
            self.output.insert("end","Please correct the following errors:\\n")
            for _,msg in errors: self.output.insert("end","• "+msg+"\\n")
            if not errors: self.output.insert("end","All fields are valid.")
        else:
            self.output.insert("end","Inline mode: each error appears beside its field.")
            if not errors: self.output.insert("end","\\nAll fields are valid.")
        self.output.config(state="disabled")
if __name__=="__main__":
    root=tk.Tk(); App(root); root.mainloop()
