user_input= input("")
try:
    http = int(user_input)
except ValueError:
    result="WRONG INPUT"
else:
   if  299>=http>=200:
    result="SUCCESS"
   elif 499>=http>=400:
    result = "CLIENT_ERROR"
   elif 599>=http>=500:
    result= "SERVER_ERROR"
   elif 199>=http>=100 or 399>=http>=300:
     result ="OTHER"
   else:
    result= "invalid input"

file = open("results.log", "a")
file.write(f"Input: {user_input} ; Result: {result}\n")
file.close()
print(result)