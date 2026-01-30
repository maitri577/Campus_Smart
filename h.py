import heapq
from datetime import datetime
import uuid



users = {}
resources = {}
requests_heap = []
confirmed_bookings = []
waiting_list = []




def parse_time(t):
    return datetime.strptime(t, "%H:%M")




def add_user():
    user_id = input("Enter user id: ")
    name = input("Enter name: ")
    role = input("Enter role (faculty/student): ")

    if role.lower() == "faculty":
        priority = 1
    else:
        priority = 2

    users[user_id] = {
        "name": name,
        "role": role,
        "priority": priority
    }

    print("✅ User added successfully")


def list_users():
    print("\n--- USERS ---")
    for uid, data in users.items():
        print(uid, data)




def add_resource():
    rid = input("Enter resource id: ")
    name = input("Enter resource name: ")

    resources[rid] = name
    print("✅ Resource added")


def list_resources():
    print("\n--- RESOURCES ---")
    for rid, name in resources.items():
        print(rid, name)




def is_overlap(resource, start, end):
    for b in confirmed_bookings:
        if b["resource"] == resource:
            if not (end <= b["start"] or start >= b["end"]):
                return True
    return False


def allocate_booking():
    if not requests_heap:
        return

    req = heapq.heappop(requests_heap)

    priority, req_time, user, resource, start, end, req_id = req

    if not is_overlap(resource, start, end):
        confirmed_bookings.append({
            "id": req_id,
            "user": user,
            "resource": resource,
            "start": start,
            "end": end
        })
        print("✅ BOOKING CONFIRMED | ID:", req_id)

    else:
        waiting_list.append(req)
        print("⏳ Added to WAITING LIST")


def request_booking():
    user_id = input("User ID: ")
    resource_id = input("Resource ID: ")

    start = parse_time(input("Start time (HH:MM): "))
    end = parse_time(input("End time (HH:MM): "))

    if user_id not in users:
        print("❌ User not found")
        return

    if resource_id not in resources:
        print("❌ Resource not found")
        return

    priority = users[user_id]["priority"]
    request_time = datetime.now()
    request_id = str(uuid.uuid4())

    request = (
        priority,
        request_time,
        user_id,
        resource_id,
        start,
        end,
        request_id
    )

    heapq.heappush(requests_heap, request)
    allocate_booking()




def cancel_booking():
    bid = input("Enter booking id: ")

    for b in confirmed_bookings:
        if b["id"] == bid:
            confirmed_bookings.remove(b)
            print("❌ Booking cancelled")
            promote_waiting()
            return

    print("Booking ID not found")


def promote_waiting():
    global waiting_list

    temp = waiting_list
    waiting_list = []

    for req in temp:
        heapq.heappush(requests_heap, req)

    allocate_booking()




def list_confirmed():
    print("\n--- CONFIRMED BOOKINGS ---")

    if not confirmed_bookings:
        print("No confirmed bookings yet.")
        return

    for b in confirmed_bookings:
        print(
            "ID:", b["id"],
            "| User:", b["user"],
            "| Resource:", b["resource"],
            "|",
            b["start"].strftime("%H:%M"),
            "-",
            b["end"].strftime("%H:%M")
        )


def list_waiting():
    print("\n--- WAITING LIST ---")

    if not waiting_list:
        print("Waiting list empty.")
        return

    for w in waiting_list:
        print(w)




def main():
    while True:
        print("\n========= SMART CAMPUS SYSTEM =========")
        print("1. Add user")
        print("2. List users")
        print("3. Add resource")
        print("4. List resources")
        print("5. Request booking")
        print("6. Cancel booking")
        print("7. View confirmed bookings")
        print("8. View waiting list")
        print("9. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_user()
        elif choice == "2":
            list_users()
        elif choice == "3":
            add_resource()
        elif choice == "4":
            list_resources()
        elif choice == "5":
            request_booking()
        elif choice == "6":
            cancel_booking()
        elif choice == "7":
            list_confirmed()
        elif choice == "8":
            list_waiting()
        elif choice == "9":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice")




if __name__ == "__main__":
    main()
