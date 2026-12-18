#%%
from pathlib import Path
from datetime import datetime 
import sys


def create_folders():
    today =str(datetime.date(datetime.now()))
    curr_dir=Path(__file__).resolve().parent
    folder = curr_dir/"Master_Vault"
    sub_folder = folder/today
    log_file = sub_folder / "entry.log"
    now = datetime.now().strftime("%H:%M:%S") # وقت الدخول بالساعة والدقيقة والثانية
    message = f"User {user} entered at {now}\n"

    Path.mkdir(folder,parents=True,exist_ok=True)
    if folder.exists():print(f"Folder Created in this path \n {Path(folder)}")
    Path.mkdir(sub_folder,exist_ok=True)
    if sub_folder.exists():
        with log_file.open("a") as f:
            f.write(message)
        print(f"Sub Folder Created in this path \n {Path(sub_folder)}")


try:
    if len(user:=sys.argv[1]) >0:
        if user == (name:="ecchi"): create_folders()
        elif user!=name : print("Go away you filthy") 
    else:raise IndexError
except IndexError:print("No name found") 



