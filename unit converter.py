def c_to_f(c):
    return (c * 9/5) + 32

def f_to_c(f):
    return (f - 32) * 5/9

def kg_to_lb(kg):
    return kg * 2.20462

def lb_to_kg(lb):
    return lb / 2.20462

def km_to_m(km):
    return km * 1000

def m_to_km(m):
    return m / 1000

def m_to_cm(m):
    return m * 100

def cm_to_m(cm):
    return cm / 100

def cm_to_mm(cm):
    return cm * 10

def mm_to_cm(mm):
    return mm / 10

# you can keep adding more functions like above

while True:
    print("\n--- Multi-Purpose Unit Converter ---")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Kilograms to Pounds")
    print("4. Pounds to Kilograms")
    print("5. Kilometers to Meters")
    print("6. Meters to Kilometers")
    print("7. Meters to Centimeters")
    print("8. Centimeters to Meters")
    print("9. Centimeters to Millimeters")
    print("10. Millimeters to Centimeters")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "0":
        print("Goodbye!")
        break

    elif choice == "1":
        c = float(input("Enter temperature in Celsius: "))
        print(f"{c}°C = {c_to_f(c):.2f}°F")

    elif choice == "2":
        f = float(input("Enter temperature in Fahrenheit: "))
        print(f"{f}°F = {f_to_c(f):.2f}°C")

    elif choice == "3":
        kg = float(input("Enter weight in Kilograms: "))
        print(f"{kg} kg = {kg_to_lb(kg):.2f} lbs")

    elif choice == "4":
        lb = float(input("Enter weight in Pounds: "))
        print(f"{lb} lbs = {lb_to_kg(lb):.2f} kg")

    elif choice == "5":
        km = float(input("Enter distance in Kilometers: "))
        print(f"{km} km = {km_to_m(km):.2f} m")

    elif choice == "6":
        m = float(input("Enter distance in Meters: "))
        print(f"{m} m = {m_to_km(m):.3f} km")

    elif choice == "7":
        m = float(input("Enter distance in Meters: "))
        print(f"{m} m = {m_to_cm(m):.2f} cm")

    elif choice == "8":
        cm = float(input("Enter distance in Centimeters: "))
        print(f"{cm} cm = {cm_to_m(cm):.2f} m")

    elif choice == "9":
        cm = float(input("Enter distance in Centimeters: "))
        print(f"{cm} cm = {cm_to_mm(cm):.2f} mm")

    elif choice == "10":
        mm = float(input("Enter distance in Millimeters: "))
        print(f"{mm} mm = {mm_to_cm(mm):.2f} cm")

    else:
        print("Invalid choice! Please try again.")
