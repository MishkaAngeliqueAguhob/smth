# Event Registration Formatter - Version 3
# Complete event registration formatter with string methods and datetime formatting

import datetime

# 1. Ask for registration details
first_name = input("Enter first name: ")
last_name = input("Enter last name: ")
section = input("Enter section: ")
event_name = input("Enter event name: ")
event_year = int(input("Enter event year: "))
event_month = int(input("Enter event month: "))
event_day = int(input("Enter event day: "))

# 2. Format text inputs using string methods
clean_first = first_name.strip().title()
clean_last = last_name.strip().title()
full_name = f"{clean_first} {clean_last}"
name_code = full_name.upper()
formatted_section = section.strip().upper()
formatted_event = event_name.strip().title()

# 3. Format event date using datetime
event_date = datetime.date(event_year, event_month, event_day)
formatted_date = f"{event_date.strftime('%B')} {event_date.day}, {event_date.year}"

# 4. Display formatted registration summary
print("\nStudent Event Registration Summary")
print(f"Name: {full_name}")
print(f"Name Code: {name_code}")
print(f"Section: {formatted_section}")
print(f"Event: {formatted_event}")
print(f"Event Date: {formatted_date}")
print("Language Used: Python")
print("String Feature Used: strip(), title(), upper()")
print("Date/Time Feature Used: datetime")
print("Registration record created successfully.")