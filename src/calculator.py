def calculate_time(minutes):
   return {
    "daily": minutes / 60,
    "weekly": minutes * 7 / 60,
    "monthly": minutes * 30 / 60,
    "yearly": minutes * 365 / 60
   }
