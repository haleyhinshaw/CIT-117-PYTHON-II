# Name: Haley Hinshaw
# Assignment: Numerology Inheritance
# Reflection:
# Share what did you like about this assignment? I liked using a dictionary to look up the life path descriptions. It's much less cluttered than lines and lines of if/elif/else statements.
# Share what you struggled with? I always have to go through and edit because I will mismatch variable names or forget a piece of the notation. 
# In your own words describe how decoration works & how does it help coders write better code? A decorator wraps a method to add behavior in an easy to read, organized way without disturbing the underlying original code. 
# Share your top 2 things you learned on this assignment:
# 1. How to convert getter methods into @property attributes.
# 2. How to inherit from a parent class using super().__init__().

from NumerologyLifePathDetails import NumerologyLifePathDetails


def is_valid_dob(dob_str):
    # Remove leading and trailing spaces
    sDobStrHMH = dob_str.strip()

    # Split the date of birth at the '/' or '-'
    if "-" in sDobStrHMH and "/" not in sDobStrHMH:
        lstPiecesHMH = sDobStrHMH.split("-")
    elif "/" in sDobStrHMH and "-" not in sDobStrHMH:
        lstPiecesHMH = sDobStrHMH.split("/")
    else:
        return False

    # Split date pieces are month, date, year
    if len(lstPiecesHMH) != 3:
        return False

    sMonthHMH, sDayHMH, sYearHMH = lstPiecesHMH

    # Make sure that the month and day are 2 digits, and the year is 4 digits
    if len(sMonthHMH) != 2 or len(sDayHMH) != 2 or len(sYearHMH) != 4:
        return False

    # Make sure only digits are used
    if not (sMonthHMH.isdigit() and sDayHMH.isdigit() and sYearHMH.isdigit()):
        return False

    # Make sure there are 8 total digits in the date of birth
    sDigitsOnlyHMH = "".join(ch for ch in sDobStrHMH if ch.isdigit())
    if len(sDigitsOnlyHMH) != 8:
        return False

    # Make sure the month value is between 1-12 and the day value is between 1 and 31
    iMonthHMH = int(sMonthHMH)
    iDayHMH = int(sDayHMH)
    if not (1 <= iMonthHMH <= 12 and 1 <= iDayHMH <= 31):
        return False

    return True


def main():
    while True:  # Prompt user to enter a name
        sNameHMH = input("Enter birth name: ").strip()
        if sNameHMH:
            break
        print("Name cannot be empty. Please enter a valid name.")

    while True:  # Prompt user to enter a DOB
        sDobHMH = input("Enter birth date (mm-dd-yyyy or mm/dd/yyyy): ").strip()
        if is_valid_dob(sDobHMH):
            break
        print("Invalid date. Please enter a full 8-digit date in mm-dd-yyyy format using '-' or '/'.")

    # Instantiate NumerologyLifePathDetails and invoke getLifePathDescription()
    objReadingHMH = NumerologyLifePathDetails(sNameHMH, sDobHMH)
    sDescriptionHMH = objReadingHMH.getLifePathDescription()

    # Display results using @property attributes (printed once)
    print(f"Name: {objReadingHMH.Name}")
    print(f"DOB: {objReadingHMH.Birthdate}")
    print(f"Life Path Number: {objReadingHMH.LifePath}")
    print(f"Life Path Description: {objReadingHMH.LifePathDescription}")
    print(f"Birth Day Number: {objReadingHMH.BirthDay}")
    print(f"Attitude Number: {objReadingHMH.Attitude}")
    print(f"Soul Number: {objReadingHMH.Soul}")
    print(f"Personality Number: {objReadingHMH.Personality}")
    print(f"Power Name Number: {objReadingHMH.PowerName}")


if __name__ == "__main__":
    main()
