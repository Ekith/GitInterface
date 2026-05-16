import logsWrite as logs
import subprocess
import os

class GitCommandRunner:
    def __init__(self, repo_path):
        if not os.path.isdir(repo_path):
            raise ValueError(f"Le dossier {repo_path} n'existe pas.")
        self.repo_path = os.path.abspath(repo_path)
        self.env = os.environ.copy()


    def run_shell(self, command, capture_output=True, check=True):
        """Exécute une commande shell arbitraire dans le repo"""
        logs.write_log(command, logs.Output.COMMAND)
        result = subprocess.run(
            command,
            shell=True,
            cwd=self.repo_path,
            env=self.env,
            capture_output=capture_output,
            text=True,
            check=check
        )
        if result.stderr:
            logs.write_log(result.stderr, logs.Output.ERROR)
        if result.stdout:
            logs.write_log(result.stdout, logs.Output.INFO)
        return result.stdout.strip()

    def run_live(self, command):
        """Exécute une commande git avec sortie live (stdout temps réel)"""
        logs.write_log(command, logs.Output.COMMAND)
        process = subprocess.Popen(
            command,
            cwd=self.repo_path,
            env=self.env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )
        for line in iter(process.stdout.readline, ''):
            line = line.rstrip()
            logs.write_log(line, logs.Output.INFO)
            # Ici tu peux faire self.gui_log_callback(line) si besoin
        process.stdout.close()
        process.wait()
        if process.returncode != 0:
            raise subprocess.CalledProcessError(process.returncode, command)

    

    def init(self):
        """Initialise un nouveau dépôt Git dans le répertoire spécifié."""
        command = "git init"
        self.run_shell(command)

    def has_git(self):
        """Vérifie si le répertoire contient un dépôt Git."""
        command = "git rev-parse --is-inside-work-tree"
        try:
            self.run_shell(command)
            return True
        except subprocess.CalledProcessError:
            return False
        
    def status(self):
        """Affiche le statut du dépôt Git."""
        command = "git status"
        return self.run_shell(command)
    
    def add(self, files="."):
        """Ajoute des fichiers au dépôt Git."""
        command = f"git add {files}"
        self.run_shell(command)
        
    def commit(self, message):
        """Effectue un commit dans le dépôt Git."""
        command = f"git commit -m '{message}'"
        self.run_shell(command)
        
    def push(self, remote="origin", branch="main"):
        """Pousse les changements vers le dépôt distant."""
        command = f"git push {remote} {branch}"
        self.run_shell(command)
        
        
    def pull(self, remote="origin", branch="main"):
        """Tire les changements depuis le dépôt distant."""
        command = f"git pull {remote} {branch}"
        self.run_shell(command)
        
        
    def log(self, n=10):
        """Affiche les derniers commits."""
        command = f"git log -n {n}"
        return self.run_shell(command)
    
    
    def branch(self):
        """Affiche les branches du dépôt Git."""
        command = "git branch"
        return self.run_shell(command)
    
    def checkout(self, branch):
        """Change de branche dans le dépôt Git."""
        command = f"git checkout {branch}"
        self.run_shell(command)
    
    
    def diff(self, commit1=None, commit2=None):
        """Affiche les différences entre deux commits."""
        if commit1 and commit2:
            command = f"git diff {commit1} {commit2}"
        elif commit1:
            command = f"git diff {commit1}"
        else:
            command = "git diff"
        return self.run_shell(command)

    def untracked_files(self):
        """Affiche les fichiers non suivis."""
        command = "git ls-files --others --exclude-standard"
        return self.run_shell(command)
    
    def staged_files(self):
        """Affiche les fichiers suivis mais non commités."""
        command = "git diff --cached --name-only"
        return self.run_shell(command)

    def unstaged_files(self):
        """Affiche les fichiers modifiés."""
        command = "git diff --name-only"
        return self.run_shell(command)
    
    def restore_add_files(self, files="."):
        command = f"git restore --staged {files}"
        self.run_shell(command)
    
    def remote(self):
        """Affiche les dépôts distants."""
        command = "git remote -v"
        return self.run_shell(command)