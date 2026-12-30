import random

topics = [
    "Mysterious facts about space",
    "Unexplained events on Earth",
    "Ancient civilizations",
    "Strange facts about oceans",
    "Amazing scientific discoveries"
]

def main():
    print("YouTube Auto Studio started!")
    print("Today's video topic:", random.choice(topics))

if __name__ == "__main__":
    main()
