passwd= input("")
length=False
has_digit=False
if len(passwd) >=12:
    length=True
    for char in passwd:
        if char.isdigit():
            has_digit=True
            break   
if length ==True and has_digit ==True:
    print("PASS")
else:
    print("FAIL")     
