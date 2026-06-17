pasta = ("Pasta Arrabiata", "Italian", 20)
biryani = ("Chicken Biryani", "Indian", 45)


all_recipes = (pasta, biryani)       # nested tuple
print(all_recipes[0][0])              # Pasta Arrabiata
print(all_recipes[1][2])              # 45
print(pasta[1:3])                     # ('Italian', 20)

for detail in pasta:
    print(" -", detail)