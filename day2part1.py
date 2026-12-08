
sequence = ['r','o','y','g','b','v']
current_pos = 'r'
distance_traveled = 0
steps = 0

with open('day2input.txt') as program:
    for letter in program.read():
        if letter in sequence:
            steps = (sequence.index(letter) - sequence.index(current_pos)) % len(sequence)
            if steps == 0:
                steps = len(sequence)
            distance_traveled += steps
            current_pos = letter
            
print(distance_traveled)