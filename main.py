import pyttsx3

if __name__ == "__main__":
    engine = pyttsx3.init()

    print("Starting RoboSpeaker")

    while True:
        x = input("Enter what you want to say: ")

        if x.lower() == "exit":
            break

        engine.say(x)
        engine.runAndWait()