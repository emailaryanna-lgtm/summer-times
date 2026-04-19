u="unit"
u=(input("do you use fahrenheit or celcius?: "))
t=float(input("What is the weather outside today?: "))
if u=="celcius":
    if t<22:
        print("Its too cold!! Wear long pants and shirt.")
    else:
        print("Its going to be warm! Wear shorts and tshirt.")

elif u=="fahrenheit":
    if t<72:
        print("Its too cold!! Wear long pants and shirt.")
    else:
        print("Its going to be warm! Wear shorts and tshirt.")