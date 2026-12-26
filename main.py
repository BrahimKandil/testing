print("Hello")
def function(text):
     print(len(text))
function("Hello")
def calc(a: int,b:int):
    return a**b
print(calc(5,2))
data = [
    ["Nom", "Âge", "Ville"],
    ["Alice", 25, "Paris"],
    ["Bob", 30, "Lyon"]
]

for row in data:
    print(f"{row[0]:<10} | {row[1]:<5} | {row[2]:<10}")



      