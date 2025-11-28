COLD_THRESHOLD = 15
HOT_THRESHOLD = 30

def get_temperature():
    while True:
        try:
            return float(input("Enter temperature in °C: "))
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def describe_temperature(temp):
    if temp < COLD_THRESHOLD:
        return "Cold"
    elif COLD_THRESHOLD <= temp <= HOT_THRESHOLD:
        return "Normal"
    else:
        return "Hot"

def main():
    temperature = get_temperature()
    print(describe_temperature(temperature))

if __name__ == "__main__":
    main()
