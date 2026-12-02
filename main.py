#DEFINING THE RULES AND VARIABLES
rate_per_km = 5.00
peak_charge = 10.00
morning_start, morning_end = 6,9
evening_start, evening_end = 16,19

#COLLECTING USER INPUTS
distance = float(input("How far are you going(km)? "))
time = int(input("What time is it(24-hour time/1-24)? "))
student = input("Are you a student (Yes/No)? ")

#INPUT VALIDATION AND FARE CALCULATION
if distance <= 0 or time < 1 or time > 24:
    print("Invalid input: Distance must be greater than zero and time must be between 0 and 24.")
else:
    fare = distance * rate_per_km

    if (morning_start <= time <= morning_end) or (evening_start <= time <= evening_end):
        fare = fare + peak_charge

        if student == "Yes":
            fare = fare - peak_charge
            print (fare)
        else:
            print (fare)

    else:
        print (fare)
        

