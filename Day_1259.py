



import pyttsx3

s = pyttsx3.init()

s.setProperty("volume", 2.0)
s.say("I'm very loud!")

s.setProperty("volume", 0.25)
s.say("I'm very quiet.")

s.runAndWait()