full_dot = '●'
empty_dot = '○'

def create_character(name, strength, intelligence, charisma):
    if type(name) is not str:
        return 'The character name should be a string'
    if name == '':
        return 'The character should have a name'
    if len(name) > 10:
        return 'The character name is too long'
    if ' ' in name:
        return 'The character name should not contain spaces'

    stats = [strength, intelligence, charisma]

    for stat in stats:
        if type(stat) is not int:
            return 'All stats should be integers'

    if strength < 1 or intelligence < 1 or charisma < 1:
        return 'All stats should be no less than 1'

    if strength > 4 or intelligence > 4 or charisma > 4:
        return 'All stats should be no more than 4'

    if sum(stats) != 7:
        return 'The character should start with 7 points'
        
    strength_line = 'STR ' + ('●' * strength) + ('○' * (10 - strength))
    intelligence_line = 'INT ' + ('●' * intelligence) + ('○' * (10 - intelligence))
    charisma_line = 'CHA ' + ('●' * charisma) + ('○' * ( 10 - charisma))

    return f"{name}\n{strength_line}\n{intelligence_line}\n{charisma_line}"

print(create_character('ren', 4, 2, 1))