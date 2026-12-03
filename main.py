# Campus Navigator
# Find the shortest path between university buildings using Dijkstra's algorithm.

def create_map():
    campus_map = {
        "Main Gate": {
            "Computer Science Building": 120,
            "Library": 180
        },
        "Computer Science Building": {
            "Main Gate": 120,
            "Commerce Building": 100,
            "Science Building": 150
        },
        "Library": {
            "Main Gate": 180,
            "Science Building": 90,
            "Cafeteria": 110
        },
        "Commerce Building": {
            "Computer Science Building": 100,
            "Science Building": 80,
            "Stadium": 200
        },
        "Science Building": {
            "Computer Science Building": 150,
            "Library": 90,
            "Commerce Building": 80,
            "Cafeteria": 100
        },
        "Cafeteria": {
            "Library": 110,
            "Science Building": 100,
            "Stadium": 130
        },
        "Stadium": {
            "Commerce Building": 200,
            "Cafeteria": 130
        }
    }

    return campus_map


def dijkstra(campus_map, start, target):
    distances = {place: float("inf") for place in campus_map}
    previous = {place: None for place in campus_map}
    unvisited = list(campus_map.keys())

    distances[start] = 0

    while unvisited:
        current = min(unvisited, key=lambda place: distances[place])

        if distances[current] == float("inf"):
            break

        unvisited.remove(current)

        if current == target:
            break

        for neighbor, distance in campus_map[current].items():
            new_distance = distances[current] + distance

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current

    if distances[target] == float("inf"):
        return None, float("inf")

    path = []
    current = target

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()
    return path, distances[target]


def main():
    campus_map = create_map()

    print("=" * 40)
    print("         CAMPUS NAVIGATOR")
    print(" Find the shortest path on campus")
    print("=" * 40)

    print("\nAvailable places:")
    for place in campus_map:
        print("-", place)

    start = input("\nEnter the starting place: ").strip()
    target = input("Enter the destination: ").strip()

    if start not in campus_map or target not in campus_map:
        print("\nPlace not found. Please use a name from the list.")
        return

    if start == target:
        print("\nYou are already at this place. Distance: 0 meters.")
        return

    path, total_distance = dijkstra(campus_map, start, target)

    if path is None:
        print("\nThere is no available route between these places.")
    else:
        print("\nShortest route:")
        print(" -> ".join(path))
        print(f"Total distance: {total_distance} meters")


if __name__ == "__main__":
    main()
