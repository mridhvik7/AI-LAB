print("Neelam Mridhvik Reddy")
print("1BM24CS344")
clauses = [
    {"American(Robert)"},
    {"Missile(T1)"},
    {"Owns(A,T1)"},
    {"Enemy(A,America)"},
    {"~Missile(T1)", "Weapon(T1)"},
    {"~Missile(T1)", "~Owns(A,T1)", "Sells(Robert,T1,A)"},
    {"~Enemy(A,America)", "Hostile(A)"},
    {
        "~American(Robert)",
        "~Weapon(T1)",
        "~Sells(Robert,T1,A)",
        "~Hostile(A)",
        "Criminal(Robert)",
    },
]


def negate(literal):
    if literal.startswith("~"):
        return literal[1:]
    return "~" + literal


def resolve(c1, c2):
    resolvents = []
    for literal in c1:
        if negate(literal) in c2:
            new_clause = (c1 - {literal}) | (c2 - {negate(literal)})
            resolvents.append(new_clause)
    return resolvents


def resolution(clauses, query):
    clauses = clauses.copy()
    clauses.append({negate(query)})
    while True:
        new_clauses = []
        n = len(clauses)
        for i in range(n):
            for j in range(i + 1, n):
                resolvents = resolve(clauses[i], clauses[j])
                for r in resolvents:
                    if not r:
                        print("Empty clause derived: {}")
                        return True
                    if r not in clauses and r not in new_clauses:
                        new_clauses.append(r)
        if not new_clauses:
            return False
        clauses.extend(new_clauses)


query = input("Enter the query: ").strip()
print("Negated Query:", negate(query))
print("\nApplying Resolution...")
if resolution(clauses, query):
    print("Result: Proved")
else:
    print("Result: Not Proved")
