# Dictionaries = A changeable, unordered collection of unique key: Value pairs.
#                Fast because they use hashing, allow us to access a value quickly.

Capitals = {"USA":"Washington DC","India":"New Dehli","China":"Beijing","Russia":"Moscow"}

Capitals.update({"Germany":"Berlin"})
Capitals.update({"USA":"Las Vegas"})
Capitals.pop("China")
Capitals.clear()

print(Capitals["Germany"])
print(Capitals.get["Germany"])
print(Capitals.keys)
print(Capitals.values)
print(Capitals.items)

for key,value in Capitals.items():
    print(key,value)