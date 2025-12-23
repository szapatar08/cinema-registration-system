import functions

seats = [{"id":"a001","status":"avaliable"},{"id":"a002","status":"avaliable"},{"id":"a003","status":"avaliable"},{"id":"a004","status":"avaliable"},{"id":"a005","status":"avaliable"}]


while True:
    try:
        system = int(input("1 - Seats available\n2 - Cancel a reservation\n3 - Show all seats\n4 - Quit\nWhat do you want to do? "))
        if system < 1 or system > 4:
            print("Enter a valid value")
        else:
            if system == 1:
                if functions.verifications.not_empthy(seats,"id"):
                    functions.cinema.show(seats,"avaliable")
                    print("")
                    _id = input("Enter the id of the seat you want to reserve, press any key to leave: ").lower()
                    match_t, i = functions.verifications.match(seats,"id",_id)
                    if match_t:
                        seats[i]["status"] = "reserve"
                        print("Sucessfully reserved\n")
            elif system == 2:
                if functions.verifications.not_empthy(seats,"id"):
                    functions.cinema.show(seats,"reserve")
                    print("")
                    _id = input("Enter the id of the seat you want to cancel, press any key to leave: ").lower()
                    match_t, i = functions.verifications.match(seats,"id",_id)
                    if match_t:
                        seats[i]["status"] = "avaliable"
                        print("Reserve sucessfully cancelled\n")
            elif system == 3:
                print("-------------------Seats-------------------")
                for i in range(len(seats)):
                    print(f"{i + 1} - {seats[i]["id"]}: {seats[i]["status"]}")
                print("")
            else:
                break
    except:
        print("Enter a valid value\n")