def productive_alternatives(minutes):
    weekly = minutes * 7
    print("\n--- What You Could Have Achieved ---")
    print(f"Study sessions: {weekly // 60}")
    print(f"Workout sessions: {weekly // 30}")
    print(f"Reading sessions: {weekly // 20}")
