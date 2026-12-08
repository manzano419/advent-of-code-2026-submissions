variables_available = {
    'r': 0,
    'o': 0,
    'y': 0,
    'g': 0,
    'b': 0,
    'v': 0
}

sequence = ['r','o','y','g','b','v']
steps = 0 
current_pos = 'r'
distance_traveled = 0

with open("day2input.txt", "r") as program:
    for letter in program.read():
        if letter in variables_available:
            variables_available[letter] += 1
        else:
            variables_available[letter] = 1

while any(count > 0 for count in variables_available.values()):
    best_letter = None
    max_steps = -1

    for letter, count in variables_available.items():
        if count > 0:
            steps = (sequence.index(letter) - sequence.index(current_pos)) % len(sequence)
            if steps == 0:
                steps = len(sequence)

            if steps > max_steps:
                max_steps = steps
                best_letter = letter

    distance_traveled += max_steps
    variables_available[best_letter] -= 1
    current_pos = best_letter

print(distance_traveled)
    


            


