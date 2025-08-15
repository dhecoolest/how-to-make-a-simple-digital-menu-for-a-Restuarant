print ("welcome to my restuarant")
print  ("This are the list of today's order")
print('''
1. Rice and stew
2. banku and okro soup
3. jollof and chicken
4. beans and gari
''')
print ("pls kindly select the food you want to buy. NB type only the number against the food")
# the order of the client
order_count = 0
order_limit=3
while order_count < order_limit:
    order = (int(input("pls place your order")))
    order_count +=1
    if order==1:
        print ("your food cost 150")
        break
    elif order==2:
        print ("your food cost 200")
        break
    elif order==3:
        print ("your food cost 250")
        break
    elif order==4:
        print ("your food cost 300")
        break
    else:
        print("Sorry! pls you didn't enter the right value")
    

    
    
