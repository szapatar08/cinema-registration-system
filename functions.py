class verifications:
    def not_empthy(_list,item_value):
        if not _list:
            print(f"There are not elements {item_value}\n")
            return False
        else:
            return True
    
    def match(_list,item,item_value):
        for i in range(len(_list)):
            if _list[i][item] == item_value:
                return True, i
        print(f"There are not elements with that {item}\n")
        return False, item
        
class cinema:
    def show(_list,item_value):
        print(f"-------------------Seats {item_value}-------------------")
        for i in range(len(_list)):
            if _list[i]["status"] == item_value:
                print(f"{i + 1} - {_list[i]["id"]}: {_list[i]["status"]}")
        return True
