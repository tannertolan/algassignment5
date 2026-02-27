"""
Greedy Algorithms Assignment
Implement three greedy algorithms for delivery optimization.
"""

import json
import time


# ============================================================================
# PART 1: PACKAGE PRIORITIZATION (Activity Selection)
# ============================================================================

def maximize_deliveries(time_windows):
    """
    Schedule the maximum number of deliveries given time window constraints.
    Returns a list of delivery_ids.
    """
    # Sort by earliest end time
    sorted_windows = sorted(time_windows, key=lambda x: x['end'])

    selected = []
    current_end = float('-inf')

    for delivery in sorted_windows:
        if delivery['start'] >= current_end:
            selected.append(delivery['delivery_id'])
            current_end = delivery['end']

    return selected


# ============================================================================
# PART 2: TRUCK LOADING (Fractional Knapsack)
# ============================================================================

def optimize_truck_load(packages, weight_limit):
    """
    Maximize total priority value within the weight constraint.
    Returns total priority, total weight, and package fractions used.
    """
    # Sort by priority-to-weight ratio
    packages_sorted = sorted(
        packages,
        key=lambda x: x['priority'] / x['weight'],
        reverse=True
    )

    remaining_weight = weight_limit
    total_priority = 0.0
    total_weight = 0.0
    loaded_packages = []

    for pkg in packages_sorted:
        if remaining_weight == 0:
            break

        if pkg['weight'] <= remaining_weight:
            loaded_packages.append({
                'package_id': pkg['package_id'],
                'fraction': 1.0
            })
            remaining_weight -= pkg['weight']
            total_weight += pkg['weight']
            total_priority += pkg['priority']
        else:
            fraction = remaining_weight / pkg['weight']
            loaded_packages.append({
                'package_id': pkg['package_id'],
                'fraction': fraction
            })
            total_weight += remaining_weight
            total_priority += pkg['priority'] * fraction
            remaining_weight = 0

    return {
        'total_priority': total_priority,
        'total_weight': total_weight,
        'packages': loaded_packages
    }


# ============================================================================
# PART 3: DRIVER ASSIGNMENT (Interval Scheduling)
# ============================================================================

def minimize_drivers(deliveries):
    """
    Assign deliveries to the minimum number of drivers needed.
    Returns number of drivers and their assignments.
    """
    # Sort deliveries by start time
    deliveries_sorted = sorted(deliveries, key=lambda x: x['start'])

    drivers = []

    for delivery in deliveries_sorted:
        assigned = False

        for driver in drivers:
            last_delivery = driver[-1]
            if last_delivery['end'] <= delivery['start']:
                driver.append(delivery)
                assigned = True
                break

        if not assigned:
            drivers.append([delivery])

    assignments = [
        [d['delivery_id'] for d in driver]
        for driver in drivers
    ]

    return {
        'num_drivers': len(drivers),
        'assignments': assignments
    }


# ============================================================================
# TESTING & BENCHMARKING
# ============================================================================

def load_scenario(filename):
    """Load a scenario from JSON file."""
    with open(f"scenarios/{filename}", "r") as f:
        return json.load(f)


def test_package_prioritization():
    print("=" * 70)
    print("TESTING PACKAGE PRIORITIZATION")
    print("=" * 70 + "\n")

    test1 = [
        {'delivery_id': 'A', 'start': 1, 'end': 2},
        {'delivery_id': 'B', 'start': 3, 'end': 4},
        {'delivery_id': 'C', 'start': 5, 'end': 6}
    ]
    result1 = maximize_deliveries(test1)
    print(f"Expected: 3 | Got: {len(result1)}\n")

    test2 = [
        {'delivery_id': 'A', 'start': 1, 'end': 5},
        {'delivery_id': 'B', 'start': 2, 'end': 4},
        {'delivery_id': 'C', 'start': 3, 'end': 6}
    ]
    result2 = maximize_deliveries(test2)
    print(f"Expected: 1–2 | Got: {len(result2)} | {result2}\n")


def test_truck_loading():
    print("=" * 70)
    print("TESTING TRUCK LOADING")
    print("=" * 70 + "\n")

    packages = [
        {'package_id': 'A', 'weight': 10, 'priority': 60},
        {'package_id': 'B', 'weight': 20, 'priority': 100},
        {'package_id': 'C', 'weight': 30, 'priority': 120}
    ]
    result = optimize_truck_load(packages, 50)
    print(f"Total priority: {result['total_priority']}")
    print(f"Total weight: {result['total_weight']}")
    print(f"Packages: {result['packages']}\n")


def test_driver_assignment():
    print("=" * 70)
    print("TESTING DRIVER ASSIGNMENT")
    print("=" * 70 + "\n")

    deliveries = [
        {'delivery_id': 'A', 'start': 1, 'end': 3},
        {'delivery_id': 'B', 'start': 2, 'end': 4},
        {'delivery_id': 'C', 'start': 4, 'end': 6},
        {'delivery_id': 'D', 'start': 5, 'end': 7}
    ]
    result = minimize_drivers(deliveries)
    print(f"Drivers needed: {result['num_drivers']}")
    print(f"Assignments: {result['assignments']}\n")


def benchmark_scenarios():
    print("\n" + "=" * 70)
    print("BENCHMARKING ON REALISTIC SCENARIOS")
    print("=" * 70 + "\n")

    data = load_scenario("package_prioritization.json")
    start = time.perf_counter()
    maximize_deliveries(data)
    print(f"Package prioritization runtime: {(time.perf_counter() - start)*1000:.4f} ms")

    data = load_scenario("truck_loading.json")
    start = time.perf_counter()
    optimize_truck_load(data['packages'], data['truck_capacity'])
    print(f"Truck loading runtime: {(time.perf_counter() - start)*1000:.4f} ms")

    data = load_scenario("driver_assignment.json")
    start = time.perf_counter()
    minimize_drivers(data)
    print(f"Driver assignment runtime: {(time.perf_counter() - start)*1000:.4f} ms")


if __name__ == "__main__":
    print("GREEDY ALGORITHMS ASSIGNMENT - COMPLETE IMPLEMENTATION\n")

    # Uncomment to run tests:
    test_package_prioritization()
    test_truck_loading()
    test_driver_assignment()
    benchmark_scenarios()