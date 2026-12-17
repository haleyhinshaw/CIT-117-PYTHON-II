# Name: Haley Hinshaw
# Assignment: Numerology Classes
# Reflection:
# What did you like about this assignment? I liked using __str__ to output the data efficiently and cleanly.
# What did you struggle with? It was challenging to decide which methods should be public vs. private.
# How would you rewrite a previous assignment using classes? In the Real Estate Analyzer program, a class could have been used to store the data as attributes and could use methods for the calculations and formatting.
# Share 2 things you learned on this assignment:
# 1. How to reduce dates into single digits.
# 2. How to use __init__ to initiate objects.


class Numerology:
    # Dictionary holds characters and their corresponding numerology values
    _dctLetterValuesHMH = {
        "A": 1, "J": 1, "S": 1,
        "B": 2, "K": 2, "T": 2,
        "C": 3, "L": 3, "U": 3,
        "D": 4, "M": 4, "V": 4,
        "E": 5, "N": 5, "W": 5,
        "F": 6, "O": 6, "X": 6,
        "G": 7, "P": 7, "Y": 7,
        "H": 8, "Q": 8, "Z": 8,
        "I": 9, "R": 9
    }

    # Separate vowels for the personality and soul numbers
    _setVowelsHMH = {"A", "E", "I", "O", "U"}

    def __init__(self, sName, sDOB):
        # Store stripped inputs as private attributes
        self.__sNameHMH = sName.strip()
        self.__sDobHMH = sDOB.strip()

        # Calculate numerology numbers
        self.__iLifePathHMH = self.__calculate_life_path()
        self.__iBirthDayHMH = self.__calculate_birth_day()
        self.__iAttitudeHMH = self.__calculate_attitude()
        self.__iSoulHMH = self.__calculate_soul()
        self.__iPersonalityHMH = self.__calculate_personality()
        self.__iPowerNameHMH = self.__calculate_power_name()

    def __reduce_to_single_digit(self, num):
        # Sum digits until num is a single digit
        while num > 9:
            iDigitSumHMH = 0
            for ch in str(num):
                iDigitSumHMH += int(ch)
            num = iDigitSumHMH
        return num

    def __sum_digits(self, text):
        # Add all digits
        iTotalHMH = 0
        for ch in text:
            if ch.isdigit():
                iTotalHMH += int(ch)
        return iTotalHMH

    def __char_value(self, ch):
        # Convert letters to numbers
        sUpperHMH = ch.upper()
        if "A" <= sUpperHMH <= "Z":
            return self._dctLetterValuesHMH.get(sUpperHMH, 0)
        return 0

    def __split_dob(self):
        # Split DOB string at '-' or '/'
        if "-" in self.__sDobHMH:
            lstPiecesHMH = self.__sDobHMH.split("-")
        elif "/" in self.__sDobHMH:
            lstPiecesHMH = self.__sDobHMH.split("/")
        else:
            lstPiecesHMH = []
        return lstPiecesHMH

    def __calculate_life_path(self):
        # Sum all digits in DOB and reduce to a single digit
        iTotalHMH = self.__sum_digits(self.__sDobHMH)
        return self.__reduce_to_single_digit(iTotalHMH)

    def __calculate_birth_day(self):
        # Extract day value and reduce to a single digit
        lstPiecesHMH = self.__split_dob()
        if len(lstPiecesHMH) >= 2:
            iDayTotalHMH = self.__sum_digits(lstPiecesHMH[1])
            return self.__reduce_to_single_digit(iDayTotalHMH)
        return 0

    def __calculate_attitude(self):
        # Sum month and day digits and reduce to a single digit
        lstPiecesHMH = self.__split_dob()
        if len(lstPiecesHMH) >= 2:
            iMonthAndDayTotalHMH = self.__sum_digits(lstPiecesHMH[0]) + self.__sum_digits(lstPiecesHMH[1])
            return self.__reduce_to_single_digit(iMonthAndDayTotalHMH)
        return 0

    def __calculate_soul(self):
        # Sum values of vowels in the name and reduce to a single digit
        iVowelTotalHMH = 0
        for ch in self.__sNameHMH:
            sUpperHMH = ch.upper()
            if sUpperHMH in self._setVowelsHMH:
                iVowelTotalHMH += self.__char_value(sUpperHMH)
        return self.__reduce_to_single_digit(iVowelTotalHMH)

    def __calculate_personality(self):
        # Sum the values of all consonants in the name and reduce to a single digit
        iConsonantTotalHMH = 0
        for ch in self.__sNameHMH:
            sUpperHMH = ch.upper()
            if "A" <= sUpperHMH <= "Z" and sUpperHMH not in self._setVowelsHMH:
                iConsonantTotalHMH += self.__char_value(sUpperHMH)
        return self.__reduce_to_single_digit(iConsonantTotalHMH)

    def __calculate_power_name(self):
        # Combine soul and personality numbers and reduce to a single digit
        iCombinedHMH = self.__iSoulHMH + self.__iPersonalityHMH
        return self.__reduce_to_single_digit(iCombinedHMH)

    # Public getters
    def getName(self):
        return self.__sNameHMH

    def getBirthdate(self):
        return self.__sDobHMH

    def getAttitude(self):
        return self.__iAttitudeHMH

    def getBirthDay(self):
        return self.__iBirthDayHMH

    def getLifePath(self):
        return self.__iLifePathHMH

    def getPersonality(self):
        return self.__iPersonalityHMH

    def getPowerName(self):
        return self.__iPowerNameHMH

    def getSoul(self):
        return self.__iSoulHMH

    # String formatting
    def __str__(self):
        return (
            f"Client Name: {self.__sNameHMH}\n"
            f"Client DOB: {self.__sDobHMH}\n"
            f"Life Path Number: {self.__iLifePathHMH}\n"
            f"Birth Day Number: {self.__iBirthDayHMH}\n"
            f"Attitude Number: {self.__iAttitudeHMH}\n"
            f"Soul Number: {self.__iSoulHMH}\n"
            f"Personality Number: {self.__iPersonalityHMH}\n"
            f"Power Name Number: {self.__iPowerNameHMH}"
        )
