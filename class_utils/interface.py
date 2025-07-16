import tkinter as tk
from tkinter.filedialog import askopenfilename, askdirectory
from tkinter import messagebox

from commandGit import GitCommandRunner


class Interface(tk.Tk):
    def __init__(self):
        super().__init__()

        self.dico_repo = {}

        self.title("Interface Example")
        self.geometry("300x200")
        self.create_widgets()
        self.create_menubar()




    def create_widgets(self):
        self.label = tk.Label(self, text="Hello, World!")
        self.label.pack(pady=20)

        self.quit_button = tk.Button(self, text="Quit", command=self.quit)
        self.quit_button.pack(pady=10)


    def refresh_label(self):
        self.label.config(text=self.dico_repo)


    def create_menubar(self):
        self.menubar = tk.Menu(self)
        self.config(menu=self.menubar)

        self.file_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="File", menu=self.file_menu)
        self.file_menu.add_command(label="Open", command=self.open_file)
        self.file_menu.add_command(label="Quick", command=lambda: self.init_repository("/home/ethan/dvp/TestGit"))
        self.file_menu.add_separator()
        self.file_menu.add_command(label="Exit", command=self.quit)



    def init_repository(self, path):
        number = len(self.dico_repo) + 1
        
        new_rep = GitCommandRunner(path)
        if not new_rep.has_git():
            answer = messagebox.askyesno("Initialize Repository", "Do you want to initialize a new Git repository?")
            if answer:
                new_rep.init()
                self.dico_repo[number] = new_rep
                messagebox.showinfo("Success", "Git repository initialized successfully.")
        else:
            self.dico_repo[number] = new_rep
            messagebox.showinfo("Success", "Git repository already exists.")
        self.refresh_label()



    def open_file(self):
        directoryname = askdirectory(initialdir="~", title="Select Directory", mustexist=True)
        if directoryname:
            self.init_repository(directoryname)
            
    

    def run(self):
        self.mainloop()
        
    
    
    
if __name__ == "__main__":
    app = Interface()
    app.run()