
dict= {"apples": 50, "bananas": 30, "oranges": 25}

dict.update({"bananas": 45})
dict["mangos"] = 15
dict.pop("oranges")

print(dict)

dict = {"apples": 50, "bananas": 30, "oranges": 25}

print(dict.get("kiwi", "Not in stock"))


keys = ["Name", "Age", "Role"]
values = ["bri", 24, "Developer"]

my_dict = {keys[i]: values[i] for i in range(len(keys))}

print(my_dict)


my_dict = {"mangos": 30, "watermelon": 7, "Grapes": 78}

print([(key, value) for key, value in my_dict.items() if value > 50])


my_dict = {"A": 1, "B": 2, "C": 3}

inverted = {value: key for key, value in my_dict.items()}

print(inverted)



default_settings = {"theme": "light", "fontsize": 12, "show_tips": True}
user_settings = {"theme": "dark", "fontsize": 14}

final_settings = {**default_settings, **user_settings}

print(final_settings)



set = {"member: bri", "member:ricky", "member: angie"}
set.add("member:abby")
set.remove("member: angie")

print(set)

set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

intersection = set1.intersection(set2)

print(intersection)
