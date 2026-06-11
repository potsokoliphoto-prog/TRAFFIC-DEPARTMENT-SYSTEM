import tkinter as tk
from tkinter import ttk, messagebox

class TrafficDeptApp:
    def __init__(self, root):
        self.root = root
        root.title("Lesotho Traffic Department System")
        root.geometry("650x520")
        root.resizable(False,False)
        root.configure(bg="#009543")

        top = tk.Label(root, text="Lesotho Department of Traffic & Transport",
                       bg="#00209F", fg="white",
                       font=("Arial", 15, "bold"), pady=10)
        top.pack(fill="x")

        self.tabs = ttk.Notebook(root)
        self.tabs.pack(expand=True, fill="both", padx=10, pady=10)

        self.vehicle_tab()
        self.license_tab()
        self.renewal_tab()

    def vehicle_tab(self):
        tab = tk.Frame(self.tabs, bg="#00209F")
        self.tabs.add(tab, text="Vehicle Registration")

        tk.Label(tab, text="Vehicle Registration",
                 bg="#009543",
                 font=("Arial",14,"bold")).pack(pady=10)

        self.vehicle = []
        for text in ["Owner Name", "National ID", "Vehicle Model", "Year"]:
            tk.Label(tab, text=text, bg="white").pack()
            e = tk.Entry(tab, width=35)
            e.pack(pady=3)
            self.vehicle.append(e)

        tk.Button(tab, text="Register Vehicle",
                  bg="#00209F", fg="white",
                  command=self.register).pack(pady=15)

    def register(self):
        if any(x.get()=="" for x in self.vehicle):
            messagebox.showerror("Error","Complete all fields")
        else:
            messagebox.showinfo("Success","Vehicle registered successfully")

    def license_tab(self):
        tab = tk.Frame(self.tabs, bg="#009543")
        self.tabs.add(tab, text="Driver License")

        tk.Label(tab, text="Driver License Application",
                 bg="#009543", fg="white",
                 font=("Arial",14,"bold")).pack(pady=10)

        self.name = tk.Entry(tab, width=35)
        self.id = tk.Entry(tab, width=35)

        for label, entry in [("Applicant Name",self.name),
                             ("National ID",self.id)]:
            tk.Label(tab,text=label,bg="#009543",fg="white").pack()
            entry.pack(pady=5)

        self.type = ttk.Combobox(tab,
            values=["Class A Motorcycle","Class B Vehicle","Class C Heavy Vehicle"],
            state="readonly")
        self.type.set("Class B Vehicle")
        self.type.pack(pady=5)

        tk.Button(tab,text="Issue License",
                  bg="#D4AF37",
                  command=self.issue).pack(pady=15)

    def issue(self):
        if not self.name.get() or not self.id.get():
            messagebox.showerror("Error","Fill in details")
        else:
            messagebox.showinfo("Success","License processed successfully")

    def renewal_tab(self):
        tab = tk.Frame(self.tabs,bg="white")
        self.tabs.add(tab,text="Renew Registration")

        tk.Label(tab,text="Registration Renewal",
                 bg="white",
                 font=("Arial",14,"bold")).pack(pady=10)

        self.reg = tk.Entry(tab,width=35)
        self.owner = tk.Entry(tab,width=35)

        for label, entry in [("Registration Number",self.reg),
                             ("Owner Name",self.owner)]:
            tk.Label(tab,text=label,bg="white").pack()
            entry.pack(pady=5)

        self.period = ttk.Combobox(tab,
            values=["6 Months","12 Months"],
            state="readonly")
        self.period.set("12 Months")
        self.period.pack()

        tk.Button(tab,text="Renew",
                  bg="#00209F",fg="white",
                  command=self.renew).pack(pady=15)

    def renew(self):
        if not self.reg.get() or not self.owner.get():
            messagebox.showerror("Error","Complete details")
        else:
            messagebox.showinfo("Success","Registration renewed")

if __name__ == "__main__":
    root=tk.Tk()
    TrafficDeptApp(root)
    root.mainloop()
