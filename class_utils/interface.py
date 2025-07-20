import tkinter as tk
from tkinter.filedialog import askopenfilename, askdirectory
from tkinter import messagebox
import os

from commandGit import GitCommandRunner
from frameRepo.frameRepo import FrameRepo


class Interface(tk.Tk):
    def __init__(self):
        super().__init__()
        
        
        self.dico_repo = {}

        self.title("Interface Example")
        self.geometry("1000x500")
        self.create_menubar()




    def refresh_frame(self):
        print(self.dico_repo)
        frame = FrameRepo(self, self.dico_repo["TestGit"])
        frame.pack_perso()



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
                self.dico_repo[os.path.basename(path)] = new_rep
                messagebox.showinfo("Success", "Git repository initialized successfully.")
        else:
            self.dico_repo[os.path.basename(path)] = new_rep
        self.refresh_frame()



    def open_file(self):
        directoryname = askdirectory(initialdir="~", title="Select Directory", mustexist=True)
        if directoryname:
            self.init_repository(directoryname)
            
    

    def run(self):
        self.mainloop()
        
    
    
    
if __name__ == "__main__":
    app = Interface()
    app.run()