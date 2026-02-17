import random 

def play_mad_libs():
    playing = True

    while playing:
        print("\nAvailable templates:")
        print("1. The Hospital")
        print("2. Camping Trip")
        print("3. Enchanted Castle")

        choice = input("\nWhich template would you like? (1, 2 or 3): ")
        if choice not in ["1", "2","3"]:
            choice = random.choice(["1", "2", "3"])
        

      
        if choice == "1":
            num = input("Enter a number: ")
            time_measure = input("Enter a measure of time: ")
            transport = input("Enter a mode of transportation: ")
            adj1 = input("Enter an adjective: ")
            adj2 = input("Enter another adjective: ")
            noun1 = input("Enter a noun: ")
            color = input("Enter a color: ")
            body_part = input("Enter a body part: ")
            verb = input("Enter a verb: ")
            num2 = input("Enter another number: ")
            noun2 = input("Enter a plural noun: ")
            doctor_noun = input("Enter a noun: ")
            body_part2 = input("Enter another body part: ")
            breakfast_verb = input("Enter a verb: ")
            breakfast_noun = input("Enter a noun: ")
            adj3 = input("Enter a final adjective: ")
            silly = input("Enter a silly word: ")
            final_noun = input("Enter a noun: ")

            print(f"""
It was about {num} {time_measure} ago when I arrived at the hospital in a {transport}.
The hospital is a {adj1} place with many {adj2} {noun1}.
The nurses have {color} {body_part}.
Before entering my room you must {verb}.
I decorated my room with {num2} {noun2}.
The doctor wore a {doctor_noun} on their {body_part2}.
Doctors {breakfast_verb} {breakfast_noun} every morning.
The most {adj3} thing here is the {silly} {final_noun}!
""")

        elif choice == "2":
            name = input("Person Name: ")
            noun1 = input("Noun: ")
            feeling1 = input("Adjective (feeling): ")
            verb1 = input("Verb: ")
            animal1 = input("Animal: ")
            color1 = input("Color: ")
            number1 = input("Number: ")
            time = input("Measure of time: ")
            silly_word = input("Silly word: ")
            noun2 = input("Another noun: ")

            print(f"""
This weekend I am going camping with {name}.
I packed my lantern and {noun1}.
I am so {feeling1} to {verb1} in a tent.
We might see a {animal1}.
The {color1} lake is beautiful.
We will hike for {number1} {time}.
At night we will tell {silly_word} stories and roast {noun2}.
""")

        elif choice == "3":
            proper_noun = input("Person's name: ")
            adj1 = input("Adjective: ")
            color = input("Color: ")
            animal = input("Animal: ")
            place = input("Place: ")
            magical_creature = input("Magical creature (plural): ")
            number = input("Number: ")
            time_measure = input("Measure of time: ")
            verb_ing = input("Verb ending in 'ing': ")
            noun = input("Noun: ")

            print(f"""
Dear {proper_noun},
I am writing from a {adj1} castle.
I arrived riding a {color} {animal} from {place}.
There are many {magical_creature} here.
I have lived here for {number} {time_measure}.
The only way to return is by {verb_ing} on a {noun}.
""")

        else:
            print("Invalid choice. Try again.")
            continue

        repeat = input("\nWould you like to play again? (yes or no): ").lower()
        if repeat not in ["yes", "y"]:
            playing = False
            print("Hope you liked it, bye <3")
play_mad_libs()


