import matplotlib.pyplot as plt

subject = ["Tamil","English","Maths","Science","Social"]
Marks = [90,92,78,82,75]

plt.title("Student chart")
plt.bar(subject,Marks,color = "green")
plt.xlabel("subject")
plt.ylabel("Marks")
plt.show()
