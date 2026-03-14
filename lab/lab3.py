weather = input("\nEnter weather (sunny/rainy/cold): ").lower()

if weather == "sunny":
    print("Wear sunglasses 😎")
elif weather == "rainy":
    print("Bring an umbrella ☔")
elif weather == "cold":
    print("Wear warm clothes 🧥")
else:
    print("Weather not recognized")