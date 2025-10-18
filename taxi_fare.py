from tensorflow.keras.models import load_model
import pandas as pd

def main():
    model = load_model('taxi_tip_rate_predicttion_model.keras')

    while True:
        miles = float(input("How many miles you travelled: "))
        time = float(input("How much time it took (in mins): ")) * 60
        fare = float(input("How much is the fare: "))

        sample = pd.DataFrame([{
                "TRIP_MILES": miles,
                "TRIP_SECONDS": time,
                "FARE": fare
            }])

        sample_dict = {name: sample[name].values for name in sample.columns}
        predictions = model.predict(sample_dict)

        
        tip = (predictions[0][0]/100)*fare
        
        print(f"You may give {tip:.2f} usd")
        
        choice = take_choice()
        if choice == 'y':
            pass
        elif choice == 'n':
            return False
        
        
def take_choice():
    choice = input("You wanna continue(y/n): ").lower()
    
    return choice

main()