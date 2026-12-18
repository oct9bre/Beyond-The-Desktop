import sys
def check_user():
    try:
        if len(user:=sys.argv[1]) >0:
            if user == (name:="ecchi"): print(f"Hello master number in name :{len(user)}")
            elif user!=name : print(f"Hello filthy casual number in your filthy name :{len(user)}")
        else:raise IndexError
    except IndexError:print("No name found") 

check_user()