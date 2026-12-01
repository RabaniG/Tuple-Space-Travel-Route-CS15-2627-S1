mission_route = (
    "Earth",
    "Luna Station",
    "Mars",
    "Europa",
    "Titan",
    "Neptune Station"
)

# Turplace Space Mission Advance Section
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


# Advance Section, user inputs destination
user_destination = input("Enter a destination: ").strip()

destination_index = -1
for index in range(len(mission_route)):
    if mission_route[index].lower() == user_destination.lower():
        destination_index = index
        break

if destination_index != -1:
    destination_name = mission_route[destination_index]
    stops_from_start = destination_index
    stops_from_end = len(mission_route) - 1 - destination_index

    print(destination_name + " is part of the mission route.")
    print("Stops from start:", stops_from_start)
    print("Stops from end:", stops_from_end)

    if destination_index == len(mission_route) - 1:
        print("This is the final stop of the journey.")
    else:
        print("Next stop:", mission_route[destination_index + 1])
else:
    print(user_destination + " is not part of the mission route.")