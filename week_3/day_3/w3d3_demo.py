# today we DUMPS

import json

people = {
    'names' : ['Chris', 'Tyler', 'Damione'],
    'job' : "python",
    'here' : True
    }

print(f"Original people: {people}")
print(f"Type of original people: {type(people)}")

dumpsd_people = json.dumps(people, indent=2, sort_keys=True)

print(f"Dumpsd people: {dumpsd_people}")
print(f"Type of dumpsd people: {type(dumpsd_people)}")

reloads_people = json.loads(dumpsd_people)

print(f"Reloads people: {reloads_people}")
print(f"Type of reloads people: {type(reloads_people)}")