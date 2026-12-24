def format_name(f_name, l_name):
    if f_name=="":
        print("enter the valid first name.")
        return ""
    elif l_name=="":
        print("enter the valid last name.")
        return ""
    else:
        formated_f_name = f_name.title()
        formated_l_name = l_name.title()
        return f"{formated_f_name} {formated_l_name}"


print(format_name("AnGEla", "YU"))
