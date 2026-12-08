from protocols import Displayable

def format_display(item: Displayable) -> str:
    return item.display_info()

#logic that used to be in main
def show_results(results, missing_routes):
    if not results:
        print("No approaching vehicles found for that stop.")

    for vehicle, route, away in results: 
        print(
            f"{format_display(route)}: "
            f"{format_display(vehicle)} is {away} stops away"
        )

    for route in missing_routes:
        print(
            f"{format_display(route)}: "
            "No live vehicles reported for this line."
        )