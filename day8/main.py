def calculate_love_score(name1,name2):
    names=name1+name2
    lower_names=names.lower()
    count1=(lower_names.count("t"))
    count2=(lower_names.count("r"))
    count3=(lower_names.count("u"))
    count4=(lower_names.count("e"))
    count9=(lower_names.count("l"))
    count10=(lower_names.count("o"))
    count11=(lower_names.count("v"))
    count12=(lower_names.count("e"))
    first=count1+count2+count3+count4
    sec=count9+count10+count11+count12
    total=int(str(first)+str(sec))
    print(total)
calculate_love_score("Guru" , "Prasath")    