for x in range(50): 
    if x % 20 == 0: 
        print("Nice")
    elif x % 15 == 0: 
        pass
    elif x % 10 == 0:
        print("fizz")
    elif x % 5 == 0: 
        print("buzz")
    elif x % 3 == 0: 
        print("lol")
    else: 
        print(x)