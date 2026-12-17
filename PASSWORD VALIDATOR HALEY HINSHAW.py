# Name: Haley Hinshaw
# Assignment: Password Validator
# Reflection:
# 1. In this assignment, I liked the variety of string methods that had to be utilized to maximize my practice of the concepts. 
# 2. I struggled the most with tracking repeating characters.
# 3. I used loops to prevent excess code and used string methods to efficiently check each password requirement.
# 4. One thing I learned on this assignment was how to track the count of repeated characters. Another thing I learned was how to extract specific characters from different words within a string.  


# Define main function
def main():
    sNameHMH = str(input("Enter full name such as John Smith: ")) # Prompt user to enter name
    sSplitPlaceholderHMH = sNameHMH.split() # Splits full name
    sInitialsHMH = sSplitPlaceholderHMH[0][0] + sSplitPlaceholderHMH[-1][0] # Stores first character of first part of name and first character of last part of name 


    bIsValidHMH = False # Loop will keep asking for a password until valid

    while not bIsValidHMH:

        sPasswordHMH = str(input("Enter new password: ")) # Prompt user to enter a password

        bPasswordValidHMH = True
        # Check if password is between 8-12 characters
        iLengthHMH = len(sPasswordHMH)
        if iLengthHMH < 8 or iLengthHMH > 12:
            print("Password must be between 8 and 12 characters.")
            bPasswordValidHMH = False

        # Check if password starts with "Pass" or "pass"
        if sPasswordHMH.lower().startswith("pass"):
            print("Password can't start with Pass.")
            bPasswordValidHMH = False

        # Check if there is at least 1 uppercase letter
        bHasUppercaseHMH = False
        for sCharHMH in sPasswordHMH:
            if sCharHMH.isupper():
                bHasUppercaseHMH = True
                break
        if not bHasUppercaseHMH:
            print("Password must contain at least 1 uppercase letter.")
            bPasswordValidHMH = False

        # Check if there is at least one lowercase letter
        bHasLowercaseHMH = False
        for sCharHMH in sPasswordHMH:
            if sCharHMH.islower():
                bHasLowercaseHMH = True
                break
        if not bHasLowercaseHMH:
            print("Password must contain at least 1 lowercase letter.")
            bPasswordValidHMH = False;


        # Check if there is at least 1 number
        bHasDigitHMH = False
        for sCharHMH in sPasswordHMH:
            if sCharHMH.isdigit():
                bHasDigitHMH = True
                break
        if not bHasDigitHMH:
            print("Password must contain at least 1 number.")
            bPasswordValidHMH = False;

        # Check if there is at least one special character
        sSpecialCharHMH = "!@#$%^"
        bHasSpecialHMH = False
        for sCharHMH in sPasswordHMH:
            if sCharHMH in sSpecialCharHMH:
                bHasSpecialHMH = True
                break
        if not bHasSpecialHMH:
            print("Password must contain at least one of these special characters: !@#$%^.")
            bPasswordValidHMH = False

        # Check if password contains user's initials
        if sInitialsHMH.lower() in sPasswordHMH.lower():
            print("Password must not contain user initials.")
            bPasswordValidHMH = False

        # Check if there are repeating characters
        sProcessedHMH = ""
        bHasRepeatedCharHMH = False
        sRepeatMsgHMH = []
        sLowerPasswordHMH = sPasswordHMH.lower()

        for sCharHMH in sLowerPasswordHMH:
            if sCharHMH not in sProcessedHMH:
                iCountHMH = sLowerPasswordHMH.count(sCharHMH)
                if iCountHMH > 1:
                    bHasRepeatedCharHMH = True
                    sRepeatMsgHMH.append(sCharHMH + ": " + str(iCountHMH) + " times")
                sProcessedHMH = sProcessedHMH + sCharHMH
        if bHasRepeatedCharHMH:
            print("These characters appear more than once: ")
            for sMsgHMH in sRepeatMsgHMH:
                print(sMsgHMH)
            bPasswordValidHMH = False
    # Validate password and display whether or not valid
        if bPasswordValidHMH:
            print("Password is valid and OK to use.")
            bIsValidHMH = True
                
    
#call Main
main()          
          
