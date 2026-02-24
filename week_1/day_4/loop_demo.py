# Here is a short loop demo about a list of teams.

team_input = input("Input a team you like (enter to quit): ")
teams = []

while team_input: #while xxxxxx is true
    team_input = input("Input a team you like (enter to quit): ")
    teams.append(team_input)
    print(f"Your teams so far: {teams}")
    

for team in teams: #for each X in a list
    print(f"You really like the {team}? They stink!")