from alternatives import productive_alternatives
from calculator import calculate_time
from validation import get_valid_minutes

print("=" * 40)
print("Welcome to Procrastination Tax")
print("Every wasted minute has a price.")
print("=" * 40)

minutes = get_valid_minutes()
results = calculate_time(minutes)

print("\n--- Procrastination Tax Report ---")
print(f"Daily tax: {results['daily']:.2f} hours")
print(f"Weekly tax: {results['weekly']:.2f} hours")
print(f"Monthly tax: {results['monthly']:.2f} hours")
print(f"Yearly tax: {results['yearly']:.2f} hours")
productive_alternatives(minutes)
