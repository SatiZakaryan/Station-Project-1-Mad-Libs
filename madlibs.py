import random
def start_game():
    print("Station Project 1: Mad Libs")
name = input("input Person Name: ")
noun1 = input("Input noun: ")
feeling1 = input("Input adjective (feeling): ")
verb1 = input("Input verb: ")
feeling2 = input("Input adjective (feeling): ")
animal1 = input("Input an animal: ")
verb2 = input ("Input a verb: ")
color1 = input("Input a color: ")
verb_ing = input("Input a verb ending in 'ing': ")
adverb_ly = ("Input an adverb ending in 'ly': ")
number1 = input("Input a number: ")
time = input("Measure of time: ")
color2 = input("Input a color: ")
animal2 = input("Input a animal: ")
number2 = input ("Input a number: ")
silly_word = input("Input a silly word: ")
noun2 = input("Input a noun again: ")

story = f"""This weekend I am going camping with {name}.
I packed my lantern, sleeping bag, and {noun1}. 
I am so {feeling1} to {verb1} in a tent. 
I am {feeling2} 2) we might see a(n) {animal1}, 
I hear they’re kind of dangerous. While we’re camping,
we are going to hike, fish, and {verb2}. 
I have heard that the {color1} lake is great for {verb_ing}.
Then we will {adverb_ly} hike through the forest for {number1} 
{time}. If I see a ({color2} {animal2} while hiking, 
I am going to bring it home as a pet! At night we will tell (Number) 
{silly_word} stories and roast {noun2} around the campfire!!"""
print("\nhere is your story <3")
print(story)

