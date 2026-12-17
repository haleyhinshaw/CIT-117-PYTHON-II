# Name: Haley Hinshaw
# Assignment: Numerology Inheritance
# Reflection:
# Share what did you like about this assignment? I liked using a dictionary to look up the life path descriptions. It's much less cluttered than lines and lines of if/elif/else statements.
# Share what you struggled with? I always have to go through and edit because I will mismatch variable names or forget a piece of the notation. 
# In your own words describe how decoration works & how does it help coders write better code? A decorator wraps a method to add behavior in an easy to read, organized way without disturbing the underlying original code. 
# Share your top 2 things you learned on this assignment:
# 1. How to convert getter methods into @property attributes.
# 2. How to inherit from a parent class using super().__init__().

from Numerology import Numerology


class NumerologyLifePathDetails(Numerology):
    # Dictionary maps Life Path numbers to descriptions 
    _dctLifePathDescriptionsHMH = {
        1: "The Independent: Wants to work/think for themselves",
        2: "The Mediator: Avoids conflict and wants love and harmony",
        3: "The Performer: Likes music, art and to perform or get attention",
        4: "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful",
        5: "The Adventurer: Likes to travel and meet others, often an extrovert",
        6: "The Inner Child: Is meant to be a parent and/or one that is young at heart",
        7: "The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality",
        8: "The Executive: Gravitates to money and power",
        9: "The Humanitarian: Helps others and/or experiences pain and learns the hard way"
    }

    def __init__(self, name, dob):
        # Invoke parent constructor 
        super().__init__(name, dob)

    # Convert parent getters to @property decorators
    @property
    def Name(self):
        return self._Numerology__sNameHMH

    @property
    def Birthdate(self):
        return self._Numerology__sDobHMH

    @property
    def Attitude(self):
        return self._Numerology__iAttitudeHMH

    @property
    def BirthDay(self):
        return self._Numerology__iBirthDayHMH

    @property
    def LifePath(self):
        return self._Numerology__iLifePathHMH

    @property
    def Personality(self):
        return self._Numerology__iPersonalityHMH

    @property
    def PowerName(self):
        return self._Numerology__iPowerNameHMH

    @property
    def Soul(self):
        return self._Numerology__iSoulHMH

    def getLifePathDescription(self):
        # Look up description using parent's LifePath property
        iLifePathHMH = self.LifePath
        return self._dctLifePathDescriptionsHMH.get(iLifePathHMH, "")

    @property
    def LifePathDescription(self):
        return self.getLifePathDescription()
