def attendence(day1, day2, day3):
    day1 = set(mail.lower() for mail in day1)
    day2 = set(mail.lower() for mail in day2)
    day3 = set(mail.lower() for mail in day3)
    all_unique = day1 | day2 | day3
    print(f"Total number of unique attendees: {len(all_unique)}")
    print(f"List of unique attendees (sorted): {sorted(all_unique)}\n")
    all_three = day1 & day2 & day3
    print(f"Attendees who attended all three days ({len(all_three)}): {sorted(all_three)}\n")
    exactly_one_day = (day1 ^ day2 ^ day3) - ((day1 & day2) | (day2 & day3) | (day1 & day3))
    print(f"Attendees who attended exactly one day ({len(exactly_one_day)}): {sorted(exactly_one_day)}\n")
    day1_day2 = day1 & day2
    day2_day3 = day2 & day3
    day1_day3 = day1 & day3
    print(f"Common attendees on day1 & day2 ({len(day1_day2)}): {sorted(day1_day2)}")
    print(f"Common attendees on day2 & day3 ({len(day2_day3)}): {sorted(day2_day3)}")
    print(f"Common attendees on day1 & day3 ({len(day1_day3)}): {sorted(day1_day3)}")
    print("\n Final Report ")
    print(f"Total unique attendees: {len(all_unique)}")
    print(f"Attended all three days: {sorted(all_three)}")
    print(f"Attended exactly one day: {sorted(exactly_one_day)}")
    print(f"Day1 & Day2 common attendees: {sorted(day1_day2)}")
    print(f"Day2 & Day3 common attendees: {sorted(day2_day3)}")
    print(f"Day1 & Day3 common attendees: {sorted(day1_day3)}")
attendence(
    ["ak@gmail.com", "y@gmail.com", "x@gmail.com"],
    ["Ak@gmail.com", "z@gmail.com"],
    ["k@gmail.com"]
)
