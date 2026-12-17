# Name: Haley Hinshaw
# Assignment: Numerology Classes

from Numerology import Numerology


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

    # Instantiate Numerology class
    objReadingHMH = Numerology(sNameHMH, sDobHMH)

    # Display results with public getters
    print(f"Name: {objReadingHMH.getName()}")
    print(f"DOB: {objReadingHMH.getBirthdate()}")
    print(f"Life Path Number: {objReadingHMH.getLifePath()}")
    print(f"Birth Day Number: {objReadingHMH.getBirthDay()}")
    print(f"Attitude Number: {objReadingHMH.getAttitude()}")
    print(f"Soul Number: {objReadingHMH.getSoul()}")
    print(f"Personality Number: {objReadingHMH.getPersonality()}")
    print(f"Power Name Number: {objReadingHMH.getPowerName()}")


if __name__ == "__main__":
    main()
