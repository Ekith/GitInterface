from .frameRepoTemplate import FrameRepoTemplate
from commandGit import GitCommandRunner

import tkinter as tk



class FrameRepo(FrameRepoTemplate):
    
    
    def __init__(self, parent, commandGit : GitCommandRunner):
        super().__init__(parent)
        
        self.commandGit = commandGit
        
        self.config_widget()
    
    
    
    def config_widget(self):
        
        self.configure_right_panel()
        
        
        
        
    def configure_right_panel(self):
        self.configure_list_box()
        self.configure_commit_button()
        
    def configure_list_box(self):  
        sf = self.commandGit.staged_files()
        uf = self.commandGit.unstaged_files() + "\n" + self.commandGit.untracked_files()
        
        sf = sf.split("\n")
        uf = uf.split("\n")
        
        self.listboxStaged.delete(0, tk.END)
        self.listboxUnstaged.delete(0, tk.END)

        print(sf, uf)
        for file in sf:
            if file != '':
                self.listboxStaged.insert(tk.END, file)
        for file in uf:
            if file != '':
                self.listboxUnstaged.insert(tk.END, file)
            
        self.listboxStaged.select_clear(0, tk.END)
        self.listboxUnstaged.select_clear(0, tk.END)

        self.listboxStaged.bind("<<ListboxSelect>>", self.listBoxClicked)
        self.listboxUnstaged.bind("<<ListboxSelect>>", self.listBoxClicked)

    def listBoxClicked(self, evt : tk.Event):

        selection = evt.widget.curselection()
        if selection:
            index = selection[0]
            data = evt.widget.get(index)

            if data != "":
                if evt.widget.winfo_name() == self.listboxUnstaged.winfo_name():
                    self.commandGit.add(data)
                elif evt.widget.winfo_name() == self.listboxStaged.winfo_name():
                    self.commandGit.restore_add_files(data)
                
            self.config_widget()

        else:
            pass
        
    def configure_commit_button(self):
        self.buttonCommit.config(command=self.buttonCommitClicked)


    def buttonCommitClicked(self):
        message = self.entryCommitMessage.get()
                
        if message != "":
            self.commandGit.commit(message)
        
        self.config_widget()