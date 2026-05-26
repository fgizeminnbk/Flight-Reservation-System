import subprocess

from loginOperations import LoginOperations
class Main:
    def __init__(self):
       
        subprocess.Popen(["python","templates/loginGUI.py"])


db=LoginOperations()
db.create_admin("G","g@gmail.com","5555555555","01/01/2000","Aa123456.")


if __name__=="__main__":
    app=Main()