travel={
    "france": ["Paris", "Lyon", "Marseille"],
    "germany":"Berlin"
}
print(travel["france"][1])
list1=["a","b","c",["d","e"]]
print(list1[3][0])
 
travel2={"france":{ "cities": ["Paris", "Lyon", "Marseille"],
                    "times_visited": 12},
                    "germany":{ "cities":["Berlin","Munich"],
                    "times_visited": 5}}    
print(travel2["germany"]["cities"][1])
print(travel2["germany"]["times_visited"])