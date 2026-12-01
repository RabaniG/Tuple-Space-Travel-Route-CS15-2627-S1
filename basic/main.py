mission_route = (
    "Earth",
    "Luna Station",
    "Mars",
    "Europa",
    "Titan",
    "Neptune Station"

)# Turplace Space Mission Basic Section
mission_route = (
    "Earth",
    "Luna Station",
    "Mars",
    "Europa",
    "Titan",
    "Neptune Station"
)

print("First destination:", mission_route[0])
print("Last destination:", mission_route[-1])
print("Total destinations:", len(mission_route))

print("\nMission route:")
for destination in mission_route:
    print(destination)

if "Europa" in mission_route:
    print("\nEuropa is included in the mission route.")
else:
    print("\nEuropa is not included in the mission route.")