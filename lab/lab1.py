mood = input("How are you? (good/bad/okay): ").lower()

if mood == "good":
    print("That's great to hear!")
elif mood == "bad":
    print("I'm sorry to hear that. Hope things get better.")
elif mood == "okay":
    print("Alright! Keep going.")
else:
    print("Thanks for sharing.")