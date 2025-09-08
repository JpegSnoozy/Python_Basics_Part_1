print("Length Converter: \n")

length = float(input("Enter a length value: "))

print("\n","What unit did you choose?")

convert = str(input("Enter here(Choose km, m or cm): "))

if convert == "km":
    km_to_m = length * 1000
    print("Meter: ", km_to_m, "m","\n")

    km_to_cm = length * 100000
    print("Centimeter: ", km_to_cm,"cm")

if convert == "m":
    m_to_km = length / 1000
    print("Kilometer: ", m_to_km, "km","\n")

    m_to_cm = length * 100
    print("Meter: ", m_to_cm, "m")

if convert == "cm":
    cm_to_km = length / 100000
    print("Kilometer: ", cm_to_km, "km", "\n")

    cm_to_m = length / 100
    print("Meter: ", cm_to_m, "m")