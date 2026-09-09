import string

INPUT_FILE = "noms.txt"
OUTPUT_NO_DOT = "noms_prefixes.txt"
OUTPUT_WITH_DOT = "noms_prefixes_avec_point.txt"

alphabet = string.ascii_lowercase  # a -> z

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    noms = [line.strip() for line in f if line.strip()]

with open(OUTPUT_NO_DOT, "w", encoding="utf-8") as f_no_dot, \
     open(OUTPUT_WITH_DOT, "w", encoding="utf-8") as f_with_dot:

    for nom in noms:
        for lettre in alphabet:
            f_no_dot.write(f"{lettre}{nom}\n")
            f_with_dot.write(f"{lettre}.{nom}\n")

print("Fichiers générés :")
print(f"- {OUTPUT_NO_DOT}")
print(f"- {OUTPUT_WITH_DOT}")

