tickets = [
    {"ticket_id": 101, "employee": "Rahul", "department": "HR", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 6, "sla_hours": 8},
    {"ticket_id": 102, "employee": "Priya", "department": "Finance", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 30, "sla_hours": 24},
    {"ticket_id": 103, "employee": "Amit", "department": "IT", "category": "Access", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 4},
    {"ticket_id": 104, "employee": "Neha", "department": "Sales", "category": "Network", "priority": "Critical", "status": "Closed", "resolution_hours": 5, "sla_hours": 4},
    {"ticket_id": 105, "employee": "Rohan", "department": "HR", "category": "Software", "priority": "Low", "status": "Closed", "resolution_hours": 20, "sla_hours": 48},
    {"ticket_id": 106, "employee": "Anjali", "department": "Finance", "category": "Hardware", "priority": "Medium", "status": "Closed", "resolution_hours": 12, "sla_hours": 24},
    {"ticket_id": 107, "employee": "Arjun", "department": "Sales", "category": "Access", "priority": "High", "status": "Closed", "resolution_hours": 3, "sla_hours": 4},
    {"ticket_id": 108, "employee": "Meera", "department": "IT", "category": "Network", "priority": "Medium", "status": "Open", "resolution_hours": None, "sla_hours": 8},
    {"ticket_id": 109, "employee": "Kabir", "department": "Finance", "category": "Access", "priority": "Critical", "status": "Closed", "resolution_hours": 10, "sla_hours": 8},
    {"ticket_id": 110, "employee": "Isha", "department": "HR", "category": "Network", "priority": "Low", "status": "Closed", "resolution_hours": 40, "sla_hours": 48},
    {"ticket_id": 111, "employee": "Dev", "department": "IT", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 9, "sla_hours": 8},
    {"ticket_id": 112, "employee": "Sara", "department": "Sales", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 18, "sla_hours": 24},
    {"ticket_id": 113, "employee": "Nikhil", "department": "Finance", "category": "Network", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 12},
    {"ticket_id": 114, "employee": "Pooja", "department": "HR", "category": "Access", "priority": "Medium", "status": "Closed", "resolution_hours": 7, "sla_hours": 8},
    {"ticket_id": 115, "employee": "Vikram", "department": "IT", "category": "Software", "priority": "Critical", "status": "Closed", "resolution_hours": 2, "sla_hours": 4},
    {"ticket_id": 116, "employee": "Tara", "department": "Sales", "category": "Hardware", "priority": "Low", "status": "Open", "resolution_hours": None, "sla_hours": 24}
]

print("All Ticket IDs:")

for ticket in tickets:
    print(ticket["ticket_id"])
    total_tickets = len(tickets)

print("Total Number of Tickets:", total_tickets)
open_count = 0
closed_count = 0

for ticket in tickets:
    if ticket["status"] == "Open":
        open_count += 1
    elif ticket["status"] == "Closed":
        closed_count += 1

print("Open Tickets:", open_count)
print("Closed Tickets:", closed_count)
priority_count = {}

for ticket in tickets:
    priority = ticket["priority"]

    if priority in priority_count:
        priority_count[priority] += 1
    else:
        priority_count[priority] = 1

print("Tickets by Priority:")

for priority, count in priority_count.items():
    print(priority, ":", count)
    department_count = {}

for ticket in tickets:
    department = ticket["department"]

    if department in department_count:
        department_count[department] += 1
    else:
        department_count[department] = 1

print("Tickets by Department:")

for department, count in department_count.items():
    print(department, ":", count)
    category_count = {}

for ticket in tickets:
    category = ticket["category"]

    if category in category_count:
        category_count[category] += 1
    else:
        category_count[category] = 1

print("Tickets by Category:")

for category, count in category_count.items():
    print(category, ":", count)
    total_resolution = 0
closed_tickets = 0

for ticket in tickets:
    if ticket["status"] == "Closed":
        total_resolution += ticket["resolution_hours"]
        closed_tickets += 1

average_resolution = total_resolution / closed_tickets

print("Average Resolution Time:", round(average_resolution, 2), "hours")
print("SLA Breached Tickets:")

for ticket in tickets:
    if ticket["status"] == "Closed" and ticket["resolution_hours"] > ticket["sla_hours"]:
        print("Ticket ID:", ticket["ticket_id"],
              "Employee:", ticket["employee"])
        def count_by_status(tickets, status):
            count = 0
            for ticket in tickets:
                if ticket["status"] == status:
                    count += 1
                    return count


print("Open Tickets:", count_by_status(tickets, "Open"))
print("Closed Tickets:", count_by_status(tickets, "Closed"))
def get_sla_breaches(tickets):
    breached_ids = []

    for ticket in tickets:
        if ticket["status"] == "Closed" and ticket["resolution_hours"] > ticket["sla_hours"]:
            breached_ids.append(ticket["ticket_id"])

    return breached_ids

print("SLA Breached Ticket IDs:", get_sla_breaches(tickets))
def department_summary(tickets):
    summary = {}

    for ticket in tickets:
        department = ticket["department"]

        if department in summary:
            summary[department] += 1
        else:
            summary[department] = 1

    return summary


print("Department Summary:", department_summary(tickets))
def count_by_status(tickets, status):
    if status not in ["Open", "Closed"]:
        return "Invalid status entered"

    count = 0

    for ticket in tickets:
        if ticket["status"] == status:
            count += 1

    return count


print("Invalid Status:", count_by_status(tickets, "Pending"))
report = {
    "total": len(tickets),
    "open": count_by_status(tickets, "Open"),
    "closed": count_by_status(tickets, "Closed"),
    "SLA breaches": len(get_sla_breaches(tickets)),
    "average resolution hours": average_resolution
}

print("Helpdesk Report:")
print(report)
import json

report_json = json.dumps(report, indent=4)

print("Formatted JSON Report:")
print(report_json)