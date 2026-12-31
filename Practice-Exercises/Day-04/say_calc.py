import pyttsx3
engine = pyttsx3.init()
print("the answer is:",50+25)
engine.say("the answer is 75")
engine.runAndWait()