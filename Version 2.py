# Event Registration Formatter - Version 2
# Cleans and formats student name, section, and event name using string methods

first_name = input("Enter first name: ")
last_name = input("Enter last name: ")
section = input("Enter section: ")
event_name = input("Enter event name: ")
event_year = input("Enter event year: ")
event_month = input("Enter event month: ")
event_day = input("Enter event day: ")

# Clean and format text inputs
clean_first = first_name.strip().title()
clean_last = last_name.strip().title()
full_name = f"{clean_first} {clean_last}"
name_code = full_name.upper()
formatted_section = section.strip().upper()
formatted_event = event_name.strip().title()

print("\nStudent Event Registration Summary")
print(f"Name: {full_name}")
print(f"Name Code: {name_code}")
print(f"Section: {formatted_section}")
print(f"Event: {formatted_event}")
print(f"Event Date: {event_month}/{event_day}/{event_year}")
print("Language Used: Python")
print("String Feature Used: strip(), title(), upper()")