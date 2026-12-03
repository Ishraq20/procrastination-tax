def get_valid_minutes():
    while True:
        try:
            minutes = int(input("Enter your daily wasted minutes: "))
            if 0 <= minutes <= 1440:
                return minutes
            print("Please enter a number between 0 and 1440.")
        except ValueError:
            print("Invalid input. Please enter a number.")
