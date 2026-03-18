phonebook=[]

while True:
    command = input("Введіть команду(add / delete / search / show /exit): ")
    if command == "exit":
        break
    elif command == "add":
        name = input("Введіть ім'я: ")
        phone = input("Введіть номер телефону: ")
        phonebook.append({"name":name, "phone":phone})
    elif command == "delete":
        id = int(input("Введіть ID користувача: "))
        phonebook.pop(id)
    elif command == "search":
        name = input("Введіть ім'я шуканого користувача: ")
        for pensil in phonebook:
            if pensil["name"] == name:
                print(f"Користувачч {pensil["name"]} -{pensil["phone"]}")
                break
        else:
            print("Он сдох на жаль")
    elif command == "show":
        for pensil in phonebook:
            print(pensil["name"], pensil["phone"])
