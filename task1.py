print("Welcome to AI in Daily Life")

while True:
    command = input("Enter app (youtube/maps/weather/exit): ").lower()

    if command == "youtube":
        print("AI Recommendation: Suggested videos based on your interests")

    elif command == "maps":
        print("AI Prediction: Fastest route suggested using traffic data")

    elif command == "weather":
        print("AI Forecast: Weather prediction using past data")

    elif command == "exit":
        print("Goodbye")
        break

    else:
        print("No AI observation available")