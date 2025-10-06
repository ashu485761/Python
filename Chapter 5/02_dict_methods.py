marks = {
    "Ashu": 100,
    "Shubham": 56,
    "Rohan": 23,
    0: "Harry"
}

# print(marks.items())
# print(marks.keys())
# print(marks.values())
# marks.update({"Ashu": 99, "Renuka": 100})
# print(marks)

print(marks.get("Ashu2")) # Prints None
print(marks["Ashu2"]) # Returns an error