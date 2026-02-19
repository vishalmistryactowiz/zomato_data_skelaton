import json

# json data load
def input_data(raw_data):
    with open(raw_data,"r") as f:
        data= json.load(f)
        return data

# process json data
def skeleton(a):
    s_dict = dict()
    for key,value in a.items():
        if isinstance(value,list):
            empty_list = [] #empty
            for val in value:
                if isinstance(val,dict):
                    empty_list.append(skeleton(val))
                else:
                    empty_list.append(type(value).__name__)
            s_dict[key] = empty_list
        elif isinstance(value , dict):
            s_dict[key] = skeleton(value)
        else:
            s_dict[key] = type(value).__name__

    return s_dict
#covert python to json data
def write_json(data):
    User_newname_input = input("Enter New File Name:- ")
    with open(User_newname_input,'w') as f:
        json.dump(data,f,indent=4)

user_input = input("Emter a file Name:")
data =input_data(user_input)
alldata=skeleton(data)
write_json(alldata)
# print(skeleton(a))



