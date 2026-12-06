import sys
members = {
    "arthur": {
        "name": "Arthur Morgan",
        "born": 1863,
        "died": 1899,
        "role": "Senior gunslinger and loyal companion",
        "tribute": "A loyal friend, forever remembered."
     },

     "hosea": {
         "name": "Hosea Matthews",
         "born": 1844,
         "died": 1899,
         "role": "Co-Founder, strategist and father figure",
         "tribute": "The wisdom of the family.",
    },
    
    "dutch": {
        "name": "Dutch vanderlinde",
        "born": 1855,
        "died": 1911,
        "role": "Founder, leader and charismatic idealist",
        "tribute": "The man with the plan."
    },

    "john": { 
       "name": "John Marston",
       "born": 1873,
       "died": 1911,
       "role": "Outlaw, brother to arthur and devoted family man",
       "tribute": "The man desperately trying to give his family a good life",
    },
    
    "cain": {
       "name": "Cain",
       "born": "Unknown",
       "died": "presumed to be 1899",
       "role": "The beloved camp dog and loyal companion to Jack Marston",
       "tribute": "A faithful companion with a warm place in the family's heart",
    },

    "uncle": {
     "name": "Uncle",
     "born": "1849 or earlier",
     "died": 1911,
     "role": "Veteran family member, storyteller and loyal friend to the Marston family",
     "tribute": "Impossible to forget. A beloved lazy member of the family",
    },

    "abigail": {
      "name": "Abigail Roberts (or marston)",
      "born": 1877,
      "died": 1914,
      "role": "Represents the family, stability and peaceful future that Arthur wants John to achieve",
      "tribute": "Johns amazing wife, devoted  mother to Jack Marston and the heart of the Marston family",
    },
    
    "jack": {
      "name": "Jack Marston",
      "born": 1895,
      "died": "presumed alive",
      "role": "Youngest member of the vanderlinde family",
      "tribute": "Son of John and Abigail Marston, carrying the legacy of the vanderlinde family and the sacrifices made for his future",
    },
}        


   

try:
    if len(sys.argv) > 1:
        choice = int(sys.argv[1].removeprefix("-"))
    else:
        for number, character in enumerate(members, start=1):
            print(f"[{number}] {members[character]['name']}")

        choice = int(input("Select a family member: "))
except ValueError:
    print("Fuck off and enter a correct number")
    sys.exit(1)
keys = list(members)
if choice < 1 or choice > len(members):
    print("Invalid selection. Family member does not exist!")
    sys.exit(1)
choice = keys[choice -1]
print(members[choice]["name"])
print("Born:", members[choice]["born"])
print("Died:", members[choice]["died"])
print(members[choice]["role"])
print(members[choice]["tribute"])
born = members[choice]["born"]
died = members[choice]["died"]
if isinstance(born, int) and isinstance(died, int):
    age = died - born
    print("Age:", age)
else:
    print("Age Unknown")
