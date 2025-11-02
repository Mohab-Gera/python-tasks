
def add_new_contact(name, phone, email):
    with open( "data.txt", "wb") as file:
        file.write(name)
        file.write(phone)
        file.write(email)
        file.close()