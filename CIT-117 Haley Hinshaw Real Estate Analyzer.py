# Name: Haley Hinshaw
# Assignment: Real Estate Analyzer
# Reflection:
# - Share what you liked about this assignment?
#   I liked building a complete data analysis pipeline and creating custom math logic.
# - Share what you struggled with?
# It occasionally got a bit confusing keeping track of all of the variable names. 
# - Which approach did you use to import the data and why did you choose it?
#   I used Python's built-in csv module and csv.reader because it is the fast, reliable, and efficient way to read csv files.
# - How many dictionaries did you use for this assignment?
#   I used three dictionaries (one for city totals, one for zip totals, and one for property type totals).
# - Share exactly 2 things you learned on this assignment:
#   1. How to calculate a median by sorting lists.
#   2. How to use dictionaries to find totals. 

import csv

def getDataInput():
    lstDataHMH = []
    sFileNameHMH = "RealEstateData.csv"

    try:
        with open(sFileNameHMH, mode='r', encoding='utf-8') as FileHMH:
            csvReaderHMH = csv.reader(FileHMH)
            next(csvReaderHMH, None)
            for RowHMH in csvReaderHMH:
                if RowHMH:
                    lstDataHMH.append(RowHMH)
    except FileNotFoundError:
        print(f"Error: The file {sFileNameHMH} was not found.")

    return lstDataHMH


def getMedian(lstValuesHMH):
    if not lstValuesHMH:
        return 0.0
    #Sort list
    lstSortedHMH = sorted(lstValuesHMH)
    iCountHMH = len(lstSortedHMH)
    #If odd, divide by 2 and use that answer as median
    if iCountHMH % 2 != 0:
        iMidIndexHMH = iCountHMH // 2
        fMedianHMH = float(lstSortedHMH[iMidIndexHMH])
    else:
        #If even, divide by 2, take that entry and entry before it, take the average
        iMidIndexHMH = iCountHMH // 2
        fValue1HMH = float(lstSortedHMH[iMidIndexHMH])
        fValue2HMH = float(lstSortedHMH[iMidIndexHMH - 1])
        fMedianHMH = (fValue1HMH + fValue2HMH) / 2

    return fMedianHMH


def Main():
    lstRecordsHMH = getDataInput()

    if not lstRecordsHMH:
        print("No data found or file could not be read.")
        return
    #Lists and dictionaries initialized
    lstPricesHMH = []
    dctCityTotalsHMH = {}
    dctZipTotalsHMH = {}
    dctTypeTotalsHMH = {}
    #Loop through records
    for lstRowHMH in lstRecordsHMH:
        sCityHMH = lstRowHMH[1].strip()
        sZipHMH = lstRowHMH[2].strip()
        sPropertyTypeHMH = lstRowHMH[7].strip()
        fPriceHMH = float(lstRowHMH[8].strip())

        lstPricesHMH.append(fPriceHMH)

        # Total up Price by City
        if sCityHMH in dctCityTotalsHMH:
            dctCityTotalsHMH[sCityHMH] += fPriceHMH
        else:
            dctCityTotalsHMH[sCityHMH] = fPriceHMH

        # Total up Price by Zip
        if sZipHMH in dctZipTotalsHMH:
            dctZipTotalsHMH[sZipHMH] += fPriceHMH
        else:
            dctZipTotalsHMH[sZipHMH] = fPriceHMH
            
        # Total up Price by Property Type
        if sPropertyTypeHMH in dctTypeTotalsHMH:
            dctTypeTotalsHMH[sPropertyTypeHMH] += fPriceHMH
        else:
            dctTypeTotalsHMH[sPropertyTypeHMH] = fPriceHMH

    # Calculations
    fMinPriceHMH = min(lstPricesHMH)
    fMaxPriceHMH = max(lstPricesHMH)
    fTotalPriceHMH = sum(lstPricesHMH)
    fAvgPriceHMH = fTotalPriceHMH / len(lstPricesHMH)
    fMedianPriceHMH = getMedian(lstPricesHMH)

    # Output statistics
    print(f"Minimum:       ${fMinPriceHMH:,.2f}")
    print(f"Maximum:       ${fMaxPriceHMH:,.2f}")
    print(f"Sum:           ${fTotalPriceHMH:,.2f}")
    print(f"Avg:           ${fAvgPriceHMH:,.2f}")
    print(f"Median:        ${fMedianPriceHMH:,.2f}")

    # Output Summaries by Property Type
    print("\nSummary by Property Type:")
    print("-" * 40)
    for sTypeHMH, fTotalHMH in dctTypeTotalsHMH.items():
        print(f"  {sTypeHMH:<20} : ${fTotalHMH:,.2f}")

    # Output Summaries by City
    print("\nSummary by City:")
    print("-" * 40)
    for sCityNameHMH, fTotalHMH in dctCityTotalsHMH.items():
        print(f"  {sCityNameHMH:<20} : ${fTotalHMH:,.2f}")

    # Output Summaries by Zip Code
    print("\nSummary by Zip Code:")
    print("-" * 40)
    for sZipCodeHMH, fTotalHMH in dctZipTotalsHMH.items():
        print(f"  {sZipCodeHMH:<20} : ${fTotalHMH:,.2f}")
        
if __name__ == "__main__":

    Main()
