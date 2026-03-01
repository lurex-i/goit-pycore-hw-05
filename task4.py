
def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Enter the argument for the command."
        except KeyError:
            return "There's no such user in the phonebook."
        except IndexError:
            return "Enter contact's name after the command."
        except :
            return "Invalid command"
    return inner

@input_error
def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."

@input_error
def change_contact(args, contacts:dict):
    name, phone = args
    contacts[name] = phone
    return f"Contact for {name} was changed."

@input_error
def show_phone(args, contacts:dict):
    name = args[0]
    return f"{name} : {contacts[name]}."

def parse_input(user_input):
    if not user_input:
        return "", []
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        match(command):
            case "close" | "exit":
                print("Good bye!")
                break

            case "hello":
                print("How can I help you?")

            case "add":
                print(add_contact(args, contacts))

            case "change":
                print(change_contact(args, contacts))

            case "phone":
                print(show_phone(args, contacts))

            case "all":
                for name, phone in contacts.items():
                    print(f"{name} : {phone}")

            case _:
                print("Invalid command.")
                print("Use one of: hello, add, change, phone, all, exit/close")


if __name__=="__main__":
    main()