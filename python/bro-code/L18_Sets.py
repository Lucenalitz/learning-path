# Sets = Collection which is unordored, unindexed. No duplicate values.

Utensils = {"Spoon","Fork","Knife"}
Dishes = {"Plate","Bowl","Cup","Knife"}

Utensils.add("Napkin")
Utensils.remove("Fork")
Utensils.clear()
Dishes.update(Utensils)
Dinner_Table = Utensils.union(Dishes)

print(Dishes.difference(Utensils))
print(Utensils.intersection(Dishes))