with open ('n.txt', 'a') as f: 
    age = int(input("ادخل عمرك: "))
    if age < 18:
        print("عمرك اقل18")
        print("سيتم اغلاق البرنامج")
    else: 
        blood=input("ادخل زمرة دمك: ")
        print("شكرا لك على المساعدة")
        
