Trotro Fare Calculator
Maame Akosua Amako Osei Mensah
Cohort
Trotro fare estimator: Takes distance in km and whether it is peak time, applies a student
discount, and prints the fare.


Description:
Calculates ride fare at 5.00 per km, adds 10.00 during peak hours (6-9 and 16-19), and waives the 10.00 peak charge for students (Yes).

Web App Link:
https://peak-fare-calculator.lovable.app/

How to Run Python:
1. Open main.py in IDLE.
2. Press F5 (or Run -> Run Module).
3. Enter distance (km), hour (1-24), and Yes or No for student.

Test Cases (Python vs. Web App):
1. Off-peak (10, 12, No)
   Python: 50.0 | Web App: [50] | Match: [Yes]
2. Peak + student (10, 7, Yes)
   Python: 50.0 | Web App: [50] | Match: [Yes]
3. Peak + non-student (10, 18, No)
   Python: 60.0 | Web App: [60] | Match: [Yes]
4. Boundary hour 9 (10, 9, No)
   Python: 60.0 | Web App: [60] | Match: [Yes]
5. Invalid input (-2, 25, No)
   Python: Invalid input: Distance must be greater than zero and time must be between 1 and 24.
   Web App: Invalid input: Distance must be greater than zero and time must be between 0 and 24. | Match: [No]



Reflection:
1. I could still recognise the fare calculations, peak hours (6–9, 16–19), student discount, and input, even though it was rewritten by Lovable.
2. Yes, off-peak fares didn't show and I spotted it during testing and updated the app. to match Python.
3. Lovable added extra styling and layout elements I didn't ask for, which looked fine but weren't important for the core logic.
4. Trotro drivers and passengers could use it on a phone, though I'd add currency labels, and clearer error messages before sharing it.


Lovable Prompts (In Order):
1. Here is my Python program. Build a simple, mobile-friendly web page that does exactly

the same thing. Keep every rule, number and condition from my code the same. Don't

add new features.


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
2. Change the design to a darker theme. I don't like the yellow. 
3. Publish my app so the dark theme is live on the site.
