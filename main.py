#Breach Bot Starter Code
breachYear = 2017

#Greets user
print("Hello! I'm Breach Bot.")
userName = input("What is your name?\n")
print("Nice to meet you " + userName)

#Recounts year of breach
todaysYear = input("What year is it?\n")
timePassed = int(todaysYear) - breachYear
print("Wow! That means it has been " + str(timePassed) + " years since National Health Services Breach.")

#Introduces breach
print("Would you like to learn about the National Health Services 2017 Breach?")
giveInfo = input("Type 'yes' or 'no'\n")

#Explains breach
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) breach details, (b) organization's response, or (c) I would like to hear your reflection")
  topic = input()
  
  if topic.lower() == "a":
    print("16 hospitals across the United Kingdom were affected by Wanna Decryptor’s ransomware attack that froze systems, encrypted files, and demanded $300 in Bitcoin, but there is no indication that patient data was stolen. It was not made clear how the cryptoworm entered the computer systems.")
  
  elif topic.lower() == "b":
    print("England’s National Health Service (NHS) worked with Synnovis and the National Crime Agency to respond to the ransomware attack and focused on patching and backups to stop hospitals from being disrupted again. The NHS had to work on rescheduling thousands of medical tests and appointments that were canceled in the wake of the attack.")
  
  elif topic.lower() == "c":
    break
  
  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")
  
  input("Press enter to continue\n")

#Introduces my take
print("\nI'm excited to share my perspective with you. Are you ready to hear my take?")
giveInfo = input("Type 'yes' or 'no'\n")

#Shares my take
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) relation to the CIA Triad, (b) my reaction, (c) my advice, or (d) none")
  topic = input()

  if topic.lower() == "a":
    print("This data breach connects to integrity because the data was scrambled and no longer useful.")

  elif topic.lower() == "b":
    print("I agree with the organization's response because I believe there weren't many options since the data was scrambled.")

  elif topic.lower() == "c":
    print("I would convince victims to take action by reaching out immediately if their medical appointments were urgent or a life-or-death issue. My advice would be to tell the affected patients to attend their appointments unless they were told the contrary and to not be afraid of the breach since it was shown not to steal any of the patient’s data.")

  elif topic.lower() == "d":
    break

  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")

  input("Press enter to continue\n")

#Chatbot ends conversation
print("Thanks for chatting with me, and I hope you learned something new!")