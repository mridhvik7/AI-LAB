print("Neelam Mridhvik Reddy")
print("1BM24CS344")
def resolve(c1, c2):
    for x in c1:
        opposite = x[1:] if x.startswith("~") else "~" + x

        if opposite in c2:
            return (c1 - {x}) | (c2 - {opposite})

    return None


kb = [
    {"~Food(Peanuts)", "Likes(John,Peanuts)"},
    {"~Eats(Anil,Peanuts)", "Killed(Anil)", "Food(Peanuts)"},
    {"Eats(Anil,Peanuts)"},
    {"~Alive(Anil)", "~Killed(Anil)"},
    {"Alive(Anil)"}
]

query = {"~Likes(John,Peanuts)"}

for clause in kb:
    result = resolve(query, clause)

    if result is not None:
        print("Resolved:", sorted(result))
        query = result

    if not query:
        print("Empty clause obtained")
        print("John likes peanuts - Proved")
        break
else:
    print("Query not proved")
