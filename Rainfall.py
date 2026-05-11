# Part 1: Average Rainfall

years = int(input("Enter the number of years: "))

total_rainfall = 0
total_months = years * 12

for year in range(1, years + 1):
    print(f"\nYear {year}")
    for month in range(1, 12 + 1):
        rainfall = float(input(f"  Enter rainfall for month {month} (in inches): "))
        total_rainfall += rainfall

average_rainfall = total_rainfall / total_months

print("\n--- Rainfall Report ---")
print(f"Total months: {total_months}")
print(f"Total rainfall: {total_rainfall:.2f} inches")
print(f"Average rainfall per month: {average_rainfall:.2f} inches")1