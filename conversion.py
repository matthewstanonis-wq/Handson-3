def feet_to_meters(num):
    return str(round(num * 0.3048, 2))

def meters_to_feet(num):
    return str(round(num / 0.3048, 2))

def displayTitle():
    print("Feet and Meters converter\n")
    
def displayMenu():
    print("Conversions Menu:\n" + "a. Feet to Meters\n" + "b. Meters to Feet\n")