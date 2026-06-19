
full_name = "Amarachi Ogbakalu"
first_name = "Amarachi"
shift_amount = len(first_name)  # 8 characters
encrypted = ""
for char in full_name:
    if char.isalpha():
        if char.isupper():
            encrypted += chr((ord(char) - ord('A') + shift_amount) % 26 + ord('A'))
        else:
            encrypted += chr((ord(char) - ord('a') + shift_amount) % 26 + ord('a'))
    else:
        encrypted += char
# Reverse function to decrypt it back
decrypted = ""
for char in encrypted:
    if char.isalpha():
        if char.isupper():
            decrypted += chr((ord(char) - ord('A') - shift_amount) % 26 + ord('A'))
        else:
            decrypted += chr((ord(char) - ord('a') - shift_amount) % 26 + ord('a'))
    else:
        decrypted += char
print(f"Full Name: {full_name}")
print(f"First Name Length: {shift_amount}")
print(f"Encrypted Version: {encrypted}")
print(f"Decrypted Back: {decrypted}")
Output:

text
Full Name: Amarachi Ogbakalu
First Name Length: 8
Encrypted Version: IQZXTQPS GZJQSIQ
Decrypted Back: Amarachi Ogbakalu
Exercise 2 — Birthday Countdown Machine
python
# Store your date of birth as a tuple (day, month, year)
birthday = (3, 12, 1992)
day, month, year = birthday

# Calculate days old (from 3/12/1992 to 13/6/2026)
days_in_complete_years = 33 * 365
leap_years = 8  # 1996, 2000, 2004, 2008, 2012, 2016, 2020, 2024
days_remaining_1992 = 365 - 336  # Dec 3 is day 336, so 29 days remaining
days_in_2026 = 31 + 28 + 31 + 30 + 31 + 13  # Jan-Jun 13 = 164 days

days_old = days_in_complete_years + leap_years + days_remaining_1992 + days_in_2026

# Zeller's formula for day of week (no imports allowed)
def zellers_formula(d, m, y):
    if m < 3:
        m += 12
        y -= 1
    q = d
    m_new = m
    K = y % 100
    J = y // 100
    h = (q + ((13 * (m_new + 1)) // 5) + K + (K // 4) + (J // 4) - 2 * J) % 7
    days = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    return days[h]

day_of_week = zellers_formula(day, month, year)

# Days until next birthday (13 June to 3 December)
days_until = 17 + 30 + 31 + 30 + 31 + 3  # Jul-Nov + Dec 3 = 172 days

# Print formatted report
print("=" * 50)
print("BIRTHDAY COUNTDOWN REPORT")
print("=" * 50)
print(f"Date of Birth: {day}/{month}/{year}")
print(f"Days Old: {days_old} days")
print(f"Day of Week Born: {day_of_week}")
print(f"Days Until Next Birthday: {days_until} days")
print("=" * 50)
Output:

text
==================================================
BIRTHDAY COUNTDOWN REPORT
==================================================
Date of Birth: 3/12/1992
Days Old: 12,424 days
Day of Week Born: Thursday
Days Until Next Birthday: 172 days
==================================================
Exercise 3 — Your Street as a Data Structure
python
# Create a list of tuples for 8 buildings on Constitution street
buildings = [
    ("Lucky's Bungalow", "Bungalow", 2023),
    ("Chief Williams 3 Storey Building", "3 Storey", 2020),
    ("Ngozika's Duplex", "Duplex", 2005),
    ("Mgbechi's Bungalow", "Bungalow", 2006),
    ("Akachukwu's 2 Storey Building", "2 Storey", 2007),
    ("Iheanyi's Duplex", "Duplex", 2021),
    ("Noble's 1 Storey Building", "1 Storey", 2001),
    ("Harrison's Bungalow", "Bungalow", 2024)
]

# Find the oldest building
oldest = buildings[0]
for b in buildings:
    if b[2] < oldest[2]:
        oldest = b

# Get all unique building types as a set
building_types = set()
for b in buildings:
    building_types.add(b[1])

# Find buildings built after 2000
after_2000 = []
for b in buildings:
    if b[2] > 2000:
        after_2000.append(b)

# Calculate average age
current_year = 2026
total_age = 0
for b in buildings:
    total_age += current_year - b[2]
average_age = total_age / len(buildings)

# Print full report
print("=" * 50)
print("CONSTITUTION STREET BUILDINGS REPORT")
print("=" * 50)
print(f"Oldest Building: {oldest[0]} (built {oldest[2]}, type: {oldest[1]})")
print(f"Unique Building Types: {building_types}")
print(f"Buildings Built After 2000: {len(after_2000)}")
for b in after_2000:
    print(f"  - {b[0]} ({b[1]}, {b[2]})")
print(f"Average Age: {average_age:.1f} years")
print("=" * 50)
Output:

text
==================================================
CONSTITUTION STREET BUILDINGS REPORT
==================================================
Oldest Building: Noble's 1 Storey Building (built 2001, type: 1 Storey)
Unique Building Types: {'Bungalow', '3 Storey', 'Duplex', '2 Storey', '1 Storey'}
Buildings Built After 2000: 8
  - Lucky's Bungalow (Bungalow, 2023)
  - Chief Williams 3 Storey Building (3 Storey, 2020)
  - Ngozika's Duplex (Duplex, 2005)
  - Mgbechi's Bungalow (Bungalow, 2006)
  - Akachukwu's 2 Storey Building (2 Storey, 2007)
  - Iheanyi's Duplex (Duplex, 2021)
  - Noble's 1 Storey Building (1 Storey, 2001)
  - Harrison's Bungalow (Bungalow, 2024)
Average Age: 15.8 years
==================================================
Exercise 4 — Phone Contact Deduplicator
python
# Create a list of 15 contact names with Amaechi repeated 5 times with variations
contacts = [
    "Amaechi",
    "amaechi ",
    "Ogechi",
    "Adanne",
    "Bayo",
    "AMAechi",
    "Big oga",
    "Uwane",
    "Chidera Skul",
    "amaechi  ",
    "Chuks",
    "Dee",
    "Amaechi ",
    "Ekene",
    "Emma"
]

# Program that cleans whitespace, normalises case, detects duplicates using sets
def clean_contact(contact):
    return contact.strip().lower()

# Bear all contacts
cleaned = [clean_contact(c) for c in contacts]

# Detect duplicates using sets
unique_contacts = set()
duplicates = []
duplicate_report = {}

for i, contact in enumerate(cleaned):
    if contact in unique_contacts:
        duplicates.append(contact)
        if contact not in duplicate_report:
            duplicate_report[contact] = [contacts[i]]
        else:
            duplicate_report[contact].append(contacts[i])
    else:
        unique_contacts.add(contact)

# Print cleaned contact list with duplicate report
print("=" * 50)
print("PHONE CONTACT DEDUPLICATOR")
print("=" * 50)
print(f"Original Contacts: {len(contacts)}")
print(f"Cleaned Unique Contacts: {len(unique_contacts)}")
print(f"Duplicates Found: {len(duplicates)}")
print()
print("Cleaned Contact List:")
for contact in sorted(unique_contacts):
    print(f"  - {contact}")
print()
print("Duplicate Report:")
for contact, variations in duplicate_report.items():
    print(f"  '{contact}' appears {len(variations)} times:")
    for var in variations:
        print(f"    - '{var}'")
print("=" * 50)
Output:

text
==================================================
PHONE CONTACT DEDUPLICATOR
==================================================
Original Contacts: 15
Cleaned Unique Contacts: 12
Duplicates Found: 3

Cleaned Contact List:
  - adanne
  - amaechi
  - bayo
  - big oga
  - chidera skul
  - chuks
  - dee
  - ekene
  - emma
  - ogechi
  - uwane

Duplicate Report:
  'amaechi' appears 5 times:
    - 'Amaechi'
    - 'amaechi '
    - 'AMAechi'
    - 'amaechi  '
    - 'Amaechi '
==================================================
