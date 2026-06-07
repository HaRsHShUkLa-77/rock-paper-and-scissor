# while True:
#     import random
#     choices=['rock', 'paper', 'scissor']
#     computer= random.choice(choices) 
#     human= input('rock, paper or scissor: ')
#     wins={
#         'rock': 'scissor',
#         'scissor':  "paper",
#         'paper': 'rock'}
#     if computer==human:
#         print(f'computer chooses {computer}, draw')
#     elif wins[human]==computer:
#         print(f'computer chooses {computer}, you win')
#     else:
#         print(f'computer chooses {computer}, computer  win')
          
while True:
    import random
    choices= ['rock', 'paper', 'scissor']
    computer=random.choice(choices)
    human= input('rock, paper, scissor: ').lower()
    wins={
         'rock': 'scissor',
        'scissor':  "paper",
        'paper': 'rock'}
    if  human not in wins:
        print('choose between rock, paper and scissor')
    elif wins[human]==computer:
        print(f'computer chooses {computer}, you win')
    elif computer==human:
        print(f'computer chooses {computer}, draw')
    else:
        print(f'computer chooses {computer}, computer  win')

    
              



































































































































































































