import tkinter as tk





class FrameRepoTemplate(tk.Frame):
    


    def __init__(self, parent):
        super().__init__(parent)
        
        self.buttonCommit : tk.Button = None
        self.buttonPush : tk.Button = None
        self.buttonPull : tk.Button = None
        self.buttonStatus : tk.Button = None    
        
        
        self.init_ui()



    def init_ui(self):
        # Initialisation de l'interface utilisateur
        self.pack()

        self.topBar()
        self.leftBar()
        self.rightBar()
        self.graph()



    def topBar(self):
        self.frameTopBar = tk.Frame(self)
        
        self.buttonCommit = tk.Button(self.frameTopBar, text="Commit")
        self.buttonCommit.pack(side='left')
        self.buttonPush = tk.Button(self.frameTopBar, text="Push")
        self.buttonPush.pack(side='left')
        self.buttonPull = tk.Button(self.frameTopBar, text="Pull")
        self.buttonPull.pack(side='left')

        self.frameTopBar.configure(bg='lightblue', borderwidth=2, relief='raised')
        self.frameTopBar.pack(side='top', anchor='nw', fill='x', expand=False)


    def leftBar(self):
        self.frameLeftBar = tk.Frame(self)
        
        self.buttonBranch = tk.Button(self.frameLeftBar, text="Branch")
        self.buttonBranch.pack(side='top')

        self.buttonRemote = tk.Button(self.frameLeftBar, text="Remote")
        self.buttonRemote.pack(side='top')

        self.frameLeftBar.configure(bg='lightgreen', borderwidth=2, relief='raised')
        self.frameLeftBar.pack(side='left', anchor='nw', fill='y', expand=False)

    def graph(self):
        self.frameGraph = tk.Frame(self)
        
        self.canvasGraph = tk.Canvas(self.frameGraph, bg='white')
        self.canvasGraph.pack(fill='both', expand=True)
        
        self.frameGraph.configure(bg='lightyellow', borderwidth=2, relief='raised')
        self.frameGraph.pack(side='left', anchor='nw', fill='both', expand=True)
        
        
    def rightBar(self):
        self.frameRightBar = tk.Frame(self)


        self.commit(self.frameRightBar)

        self.frameRightBar.configure(bg='lightcoral', borderwidth=2, relief='raised')
        self.frameRightBar.pack(side='right', anchor='ne', fill='y', expand=False)




    def commit(self, frame):
        list_staged_file = None
        list_unstaged_file = None
        
        self.listboxStaged = tk.Listbox(frame, listvariable=list_staged_file)
        self.listboxStaged.pack(side='top', fill='both', expand=False)

        self.listboxUnstaged = tk.Listbox(frame, listvariable=list_unstaged_file)
        self.listboxUnstaged.pack(side='top', fill='both', expand=False)
        
        self.entryCommitMessage = tk.Entry(frame)
        self.entryCommitMessage.pack(side='top', fill='both', expand=False)

    def pack_perso(self):
        # Méthode pour packer le frame avec des options personnalisées
        self.configure(bg='green')
        self.pack(anchor='nw', fill='both', expand=True)
        
        # Exemple de configuration de la taille minimale
        # self.pack_propagate(False)
        # self.config(width=800, height=600)