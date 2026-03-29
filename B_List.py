justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]

# 1. Number of members
print("Step 1:", len(justice_league))

# 2. Add Batgirl & Nightwing
justice_league.append("Batgirl")
justice_league.append("Nightwing")
print("Step 2:", justice_league)

# 3. Move Wonder Woman to front
justice_league.remove("Wonder Woman")
justice_league.insert(0, "Wonder Woman")
print("Step 3:", justice_league)

# 4. Separate Aquaman & Flash
justice_league.remove("Green Lantern")
justice_league.insert(justice_league.index("Aquaman") + 1, "Green Lantern")
print("Step 4:", justice_league)

# 5. Replace entire list
justice_league = ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]
print("Step 5:", justice_league)

# 6. Sort alphabetically
justice_league.sort()
print("Step 6:", justice_league)

print("New Leader:", justice_league[0])