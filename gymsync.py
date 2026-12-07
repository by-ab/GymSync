import csv
from datetime import datetime

FILE = "gym_bookings.csv"
FIELDS = ["student_id", "name", "day", "slot", "time"]
MAX_CAPACITY = 20

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

SLOTS = [
    ("06:00", "07:00"), ("07:00", "08:00"), ("08:00", "09:00"),
    ("09:00", "10:00"), ("10:00", "11:00"), ("11:00", "12:00"),
    ("12:00", "13:00"), ("13:00", "14:00"), ("14:00", "15:00"),
    ("15:00", "16:00"), ("16:00", "17:00"), ("17:00", "18:00"),
    ("18:00", "19:00"), ("19:00", "20:00"), ("20:00", "21:00"),
    ("21:00", "22:00"),
]


def show_days():
    print("\nPick a Day:")
    for i, d in enumerate(DAYS, start=1):
        print(f"{i}. {d}")


def show_slots():
    print("\nAvailable Slots:")
    for i, (start, end) in enumerate(SLOTS, start=1):
        print(f"{i:>3}. {start} - {end}")


def day_has_passed(day_no):
    today = datetime.now().weekday()
    return (day_no - 1) < today


def load_bookings():
    try:
        with open(FILE, newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []


def check_student_conflict(bookings, student_id, day, slot_no):
    for b in bookings:
        if b["student_id"] == student_id and b["day"] == day and b["slot"] == str(slot_no):
            return True
    return False


def check_capacity(bookings, day, slot_no):
    count = 0
    for b in bookings:
        if b["day"] == day and b["slot"] == str(slot_no):
            count += 1
    return count

def count_student_slots_for_day(bookings, student_id, day):
    count = 0
    for b in bookings:
        if b["student_id"] == student_id and b["day"] == day:
            count += 1
    return count 

def find_next_free_slot(bookings, day, start_slot):
    for s in range(start_slot + 1, len(SLOTS) + 1):
        if check_capacity(bookings, day, s) < MAX_CAPACITY:
            return s
    return None

def slot_has_passed(day_no, slot_no):
    today = datetime.now().weekday()
    if (day_no - 1) != today:
        return False
    now = datetime.now()
    start_str, _ = SLOTS[slot_no - 1]
    start_hour, start_min = map(int, start_str.split(":"))
    return (start_hour, start_min) <= (now.hour, now.minute)
    
def book_slot():
    show_days()
    try:
        day_no = int(input(f"Enter Day (1-{len(DAYS)}): ").strip())
    except ValueError:
        print("Invalid input. Day must be a number.")
        return

    if day_no < 1 or day_no > len(DAYS):
        print(f"Invalid day. Please choose between 1 and {len(DAYS)}.")
        return

    if day_has_passed(day_no):
        print(f"{DAYS[day_no - 1]} has already passed this week. Pick another day.")
        return

    day = DAYS[day_no - 1]
    show_slots()

    try:
        slot_no = int(input(f"Enter Slot (1-{len(SLOTS)}): ").strip())
    except ValueError:
        print("Invalid input. Slot must be a number.")
        return

    if slot_no < 1 or slot_no > len(SLOTS):
        print(f"Invalid slot. Please choose between 1 and {len(SLOTS)}.")
        return

    if slot_has_passed(day_no, slot_no):
        start, end = SLOTS[slot_no - 1]
        print(f"Slot {start}-{end} has already passed today. Pick a later slot.")
        return

    student_id = input("Enter Student ID: ").strip()
    name = input("Enter Name: ").strip()

    bookings = load_bookings()

    if check_student_conflict(bookings, student_id, day, slot_no):
        start, end = SLOTS[slot_no - 1]
        print(f"Conflict! {name} already booked {day} {start}-{end}.")
        return

    if count_student_slots_for_day(bookings, student_id, day) >= 2:
        print(f"{name} already has 2 bookings on {day}. Max 2 per day per student.")
        return

    count = check_capacity(bookings, day, slot_no)
    if count >= MAX_CAPACITY:
        start, end = SLOTS[slot_no - 1]
        print(f"Slot {start}-{end} on {day} is FULL ({count}/{MAX_CAPACITY}).")
        nxt = find_next_free_slot(bookings, day, slot_no)
        if nxt:
            ns, ne = SLOTS[nxt - 1]
            print(f"Suggestion: Try Slot {nxt} ({ns} - {ne}) instead.")
        else:
            print(f"No free slots remaining on {day}. Try another day.")
        return

    start, end = SLOTS[slot_no - 1]
    with open(FILE, "a+", newline="") as f:
        f.seek(0)
        first_line = f.readline().strip()
        expected_header = ",".join(FIELDS)
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if first_line != expected_header:
            writer.writeheader()
        writer.writerow({
            "student_id": student_id,
            "name": name,
            "day": day,
            "slot": slot_no,
            "time": f"{start}-{end}",
        })

    print(f"Booking confirmed: {name}, {day} {start}-{end}.")
    


def cancel_booking():
    student_id = input("Enter Student ID: ").strip()
    bookings = load_bookings()

    my_bookings = [b for b in bookings if b["student_id"] == student_id]

    if not my_bookings:
        print(f"No bookings found for {student_id}.")
        return

    print(f"\nBookings for {student_id}:")
    print(f"{'#':<5}{'Day':<12}{'Slot':<8}{'Time'}")
    print("-" * 40)
    for i, b in enumerate(my_bookings, start=1):
        print(f"{i:<5}{b['day']:<12}{b['slot']:<8}{b['time']}")

    try:
        choice = int(input(f"\nEnter booking number to cancel (1-{len(my_bookings)}): ").strip())
    except ValueError:
        print("Invalid input.")
        return

    if choice < 1 or choice > len(my_bookings):
        print("Invalid choice.")
        return

    target = my_bookings[choice - 1]
    new_bookings = [b for b in bookings if b != target]

    with open(FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(new_bookings)

    print(f"Cancelled: {target['day']} {target['time']} for {student_id}.")


def view_availability():
    show_days()
    try:
        day_no = int(input(f"Enter Day (1-{len(DAYS)}): ").strip())
    except ValueError:
        print("Invalid input. Day must be a number.")
        return

    if day_no < 1 or day_no > len(DAYS):
        print(f"Invalid day. Please choose between 1 and {len(DAYS)}.")
        return

    if day_has_passed(day_no):
        print(f"{DAYS[day_no - 1]} has already passed this week. No bookings possible.")
        return

    day = DAYS[day_no - 1]
    bookings = load_bookings()

    print(f"\nAvailability for {day}:")
    print(f"{'Slot':<6}{'Time':<18}{'Booked':<10}{'Status'}")
    print("-" * 48)
    for i, (start, end) in enumerate(SLOTS, start=1):
        count = check_capacity(bookings, day, i)
        if slot_has_passed(day_no, i):
            status = "Passed"
        elif count >= MAX_CAPACITY:
            status = "FULL"
        else:
            status = "Available"
        print(f"{i:<6}{start}-{end:<12}{count}/{MAX_CAPACITY:<8}{status}")


while True:
        print("\n===== GymSync - Campus Gym Slot Booking =====")
        print("1. Book a Slot")
        print("2. Cancel a Booking")
        print("3. View Availability")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            book_slot()
        elif choice == "2":
            cancel_booking()
        elif choice == "3":
            view_availability()
        elif choice == "4":
            print("Exiting GymSync. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-4.")

