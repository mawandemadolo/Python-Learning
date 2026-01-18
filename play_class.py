from class_anatomy import Pet


def play():
    animals = {}
    option = ""
    base_prompt = """
        Quit
        Adopt <petname_with_no_spaces_please>
        Greet <petname>
        Teach <petname> <word>
        Feed <petname>

        Choice: """
    feedback = ""
    while True:
        print(feedback)
        feedback = ""
        action = input(base_prompt)
        words = action.split()
        if len(words) > 0:
            command = words[0]
        else:
            command = None
        if command == "Quit":
            print("Exiting...")
            return
        elif command == "Adopt" and len(words) > 1:
            name = words[1]
            if name in animals:
                feedback += "You already have a pet with that name\n"
            else:
                animals[name] = (Pet(name))
        elif command == "Greet" and len(words) > 1:
            name = words[1]
            try:
                animals[name].hi()
            except:
                feedback += "I didn't recognize that pet name. Please try again.\n"
        elif command == "Teach" and len(words) > 2:
            name = words[1]
            word = words[2]
            if name not in animals:
                feedback += "I didn't recognize that pet name. Please try again."
            else:
                pet = animals[name]
                pet.teach(word)
        elif command == "Feed" and len(words) > 1:
            name = words[1]
            try:
                animals[name].feed()
            except:
                feedback += "I didn't recognize that pet name. Please try again."
        else:
            feedback+= "I didn't understand that. Please try again."

        for pet in animals.values():
            pet.clock_tick()
            feedback += "\n" + pet.__str__()

play()
