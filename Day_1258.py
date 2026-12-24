



import pyttsx3

s = pyttsx3.init()

s.setProperty("rate", 200)
s.say("This is a test")

s.setProperty("rate", 50)
s.say("This is another test")

s.runAndWait()