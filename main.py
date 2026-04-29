test_settings = {'hey': "12", 'hoy': "45"}

def add_setting(dictionary, tuple_ ):
    key = tuple_[0].lower()
    value = tuple_[1].lower()
    if key in dictionary:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    else:
        dictionary[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(dictionary, tuple_):
    key = tuple_[0].lower()
    value = tuple_[1].lower()
    
    if key in dictionary:
        dictionary[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."    

def delete_setting(dictionary, key_):
    key = key_.lower()
    
    if key in dictionary:
        del dictionary[key]
        return f"Setting '{key}' deleted successfully!"  
    else:
        return "Setting not found!"

def view_settings(dictionary):
    if dictionary == {}:
        return "No settings available."
    else:
        result = "Current User Settings:\n"
        for first, second in dictionary.items():
            first = first.capitalize()

            result += f"{first}: {second}\n"
        return result
