#TestCase 1:
#input: Yarr Har
#output: 1

#Test case 2:
#Ahoy m'hearties
#Yo ho ho and a bottle of rrrrum
#Tharrrr be th' treasure
#output: 2

#Test case 3:
#input: Hello, how are you?
#output: 0

#Test case 4:
#input:
#output: 0


bot = input("What did Bob just say?? ")
rr = int("rr" in bot)
while bot != "":
    bot = input("What did Bob just say?? ")
    print(f"he just said {rr} rolled r's")
