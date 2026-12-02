
import csv

Searching = True

with open("Robotics_Inventory.csv") as file:
    reader = csv.reader(file)
    data = list(reader)


def bubble_sort(records):
    n = len(records)
    for i in range(n):
        for j in range(0, n - i - 1):
            if records[j][0] > records[j + 1][0]:
                records[j], records[j + 1] = records[j + 1], records[j]


def linear_search(records, target_id):
    attempts = 0
    for record in records:
        attempts += 1
        if record[0] == target_id:
            print(attempts)
            return record

    return None


def binary_search(records, target_id):
    attempts = 0
    low = 0
    high = len(records) - 1

    while low <= high:
        mid = (low + high) // 2
        guess = records[mid][0]
        attempts += 1
        if guess == target_id:
            print(attempts)
            return records[mid]
        elif guess < target_id:
            low = mid + 1
        else:
            high = mid - 1

    return None


def main():
    global Searching

    records = data[1:]

    bubble_sort(records)

    print("Robotics Inventory Search")
    print("-------------------------")

    while Searching:
        search_id = input("\nEnter an ID to search for: ")
        sort_method = input("Use linear or binary search, or exit (L/B/E): ")

        if sort_method.lower() in ("linear", "l"):
            result = linear_search(records, search_id)

        elif sort_method.lower() in ("binary", "b"):
            result = binary_search(records, search_id)

        elif sort_method.lower() in ("exit", "e"):
            Searching = False
            break

        else:
            print("Invalid option. Please enter L, B, or E.")
            continue

        if result is None:
            print("No record found.")
        else:
            print(f"ID: {result[0]}")
            print(f"Name: {result[1]}")
            print(f"Category: {result[2]}")
            print(f"Location: {result[3]}")


main()
