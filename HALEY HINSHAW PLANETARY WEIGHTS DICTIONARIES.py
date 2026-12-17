#Name: Haley Hinshaw
#Assignment: Planetary Weights Dictionaries
#Reflection:
#   - What did you like about this assignment?
#In this assignment, I liked being able to pull the historical data.  
#   - What did you struggle with?
# Pickling was probably the hardest part of th assignment. 
#   - How did you like working with dictionaries and pickling concepts?
# They're very cool and I thought they worked perfectly for this assignment. 
#   - Share exactly 2 things you learned on this assignment:
#     1. I learned how to align output (:<10)
#     2. I learned how to use a try/except to handle a FileNotFoundError to verify if a file doesn't exist

import pickle

def main():
    # Create dictionary that holds conversion factor for each planet
    dictPlanetGravityFactorsHMH = {
        "Mercury": 0.38,
        "Venus": 0.91,
        "Moon": 0.165,
        "Mars": 0.38,
        "Jupiter": 2.34,
        "Saturn": 0.93,
        "Uranus": 0.92,
        "Neptune": 1.12,
        "Pluto": 0.066
    }
    
    # Open pickling file
    sFileNameHMH = "hhPlanetaryWeights.db"
    
    # Try/except to see if file does not exist
    try:
        with open(sFileNameHMH, "rb") as fFileHMH:
            # Transfer contents of .db file into dictionary
            dictPlanetHistoryHMH = pickle.load(fFileHMH)
    except FileNotFoundError:
        dictPlanetHistoryHMH = {}

    sShowHistoryHMH = input("Would you like to see the history? y/n: ")
    
    # If y, print previous entries in dictionary[cite: 2]
    if sShowHistoryHMH.lower() == 'y':
        for sNameKeyHMH, dictWeightsValHMH in dictPlanetHistoryHMH.items():
            print(f"\n{sNameKeyHMH}, here are your weights on our Solar System's Planets")
            for sPlanetHMH, fWeightHMH in dictWeightsValHMH.items():
                print(f"Weight on {sPlanetHMH:<10}: {fWeightHMH:10.2f}")

    while True:
        # Prompt user for unique name[cite: 2]
        sUniqueNameHMH = input("\nWhat is your name (enter key to quit): ")

        # Blank name exits loop[cite: 2]
        if sUniqueNameHMH == "":
            break

        sNameLowerHMH = sUniqueNameHMH.lower()

        # Check if name is in history[cite: 2]
        bNameExistsHMH = False
        for sExistingNameHMH in dictPlanetHistoryHMH.keys():
            if sExistingNameHMH.lower() == sNameLowerHMH:
                bNameExistsHMH = True
                break

        if bNameExistsHMH:
            print(f"{sUniqueNameHMH} is already in the history file. Enter a unique name.")
            continue

        # Prompt user for their Earth weight[cite: 2]
        while True:
            try:
                fEarthWeightHMH = float(input("What is your weight: "))
                break
            except ValueError:
                print("Invalid numeric data. Please enter a valid number for your weight.")

        # Declare dictionary dictPersonWeights[cite: 2]
        dictPersonWeightsHMH = {}
        
        # Calculate and output weight for each planet[cite: 2]
        print(f"{sUniqueNameHMH}, here are your weights on our Solar System's planets.")

        for sPlanetHMH, fFactorHMH in dictPlanetGravityFactorsHMH.items():
            fPlanetWeightHMH = fEarthWeightHMH * fFactorHMH

            dictPersonWeightsHMH[sPlanetHMH] = fPlanetWeightHMH

            print(f"Weight on {sPlanetHMH:<10}: {fPlanetWeightHMH:10.2f}")
            
        dictPlanetHistoryHMH[sUniqueNameHMH] = dictPersonWeightsHMH
        
    # pickle/output to db file
    with open(sFileNameHMH, "wb") as fFileHMH:
        pickle.dump(dictPlanetHistoryHMH, fFileHMH)


main()
