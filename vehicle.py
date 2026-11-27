import sys 
vehicle = sys.arg[1]
hours = int(sys.argv[2])
if vehicle=="two":
    rate=20
elif vehicle=="four":
    rate=50
elif vehicle=="heavy":
    rate=100
else:
    print("invalid vehicle type")
    print("Vehicle Type:",vehicle)
    print("parking Duration:",hours)
    print("Total Parking Fee:",fee)
    print ("Total Fee:",rate*hours)