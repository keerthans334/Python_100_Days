def format_name(first_name,last_name):
    return first_name.title()+" "+last_name.title()
fname=input("enter your first name: ")
lname=input("enter your last name: ")
print(format_name(fname,lname))