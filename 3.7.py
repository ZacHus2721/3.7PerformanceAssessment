print("zachus2721")

import matplotlib.pyplot as plt

studentId = "zachus2721"

ballrooms = ["Ballroom 1", "Ballroom 2", "Ballroom 3"]
capacities = [25000, 11000, 5000]

demographics = ["Children", "Adults", "Teens"]
people = [18000, 13000, 10000]

print("Student ID:", studentId)
print()
print("Ballroom Capacity")
print("-----------------------------")
print("Ballroom 1:", capacities[0])
print("Ballroom 2:", capacities[1])
print("Ballroom 3:", capacities[2])
print("-----------------------------")

plt.bar(ballrooms, capacities)
plt.title("Ballroom Capacity")
plt.xlabel("Ballrooms")
plt.ylabel("Number of People")
plt.show()

plt.pie(people, labels=demographics, autopct="%1.1f%%")
plt.title("Event Demographics")
plt.show()
