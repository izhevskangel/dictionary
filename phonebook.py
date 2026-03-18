phonebook=[]

while True:
    command = input("Введіть команду(add/ delete/ search/ show/exit): ")
    if command == "exit":
        break
    elif command == "add":
        name = input("Введіть ім'я: ")
        phone = input("Введіть номер телефону: ")
        phonebook.append({"name":name, "phone":phone})

