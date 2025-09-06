# 1. Import the random module to generate random choices for the computer.
import random 

# 2. Create subjects
subjects = [
    "Sharaukh Khan",
    "Virat Kohli",
    "Nirmala Sitharaman",
    "A Mumbai Cat",
    "A Group of Monkeys",
    "Prime Minister Modi",
    "Auto Rickshaw Driver from Delhi"
]

actions = [
    "discovers",
    "wins",
    "starts",
    "becomes",
    "launches",
    "runs",
    "teaches"
]

objects = [
    "a new planet",
    "the Nobel Prize in Physics",
    "a new fashion trend",
    "a viral meme",
    "a new app",
    "for President of the USA",
    "a masterclass on cooking"
]

# 3. Start the headline generation loop
while True:
    # 4. Randomly select a subject, action, and object
    subject = random.choice(subjects)
    action = random.choice(actions)
    obj = random.choice(objects)

    # 5. Generate the headline
    headline = f" BREAKING NEWS: {subject} {action} {obj}!"

    # 6. Print the generated headline
    print("\n" + headline)

    # 7. Ask if the user wants to generate another headline
    another = input("Do you want to generate another headline? (yes/no): ").strip().lower() 
    # strip() to remove any leading/trailing spaces
    if another == "no":
        break
    
# print goodbye message
print("Thank you for using the Fake News Headline Generator! Goodbye!")