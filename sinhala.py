'''
sinhala.py
Handles conversion with sinhala script as input
Sinhala script used from the 8th century to the present. Evolved from Grantha.
'''

from charsets import chars_Sinhala, chars_Grantha, sinhala_archaic_numbers, digits_Latin, chars_Devanagari, chars_Tamil

#Functions
def to_Gr(text):#Converts to Grantha script
    #Declaration
    output=""
    zwj='\u200D'#Zero Width Joiner
    skip_count=0

    #Processing
    for i, character in enumerate(text):
        #Skip Iteration
        if skip_count>0:
            skip_count-=1#Decrement
            continue#Skip

        #Next chars
        if i<len(text)-1:
            char_next=text[i+1]
        else:
            char_next=''

        #Consonants
        if character in chars_Sinhala["consonants"]:
            index=chars_Sinhala["consonants"].index(character)
            if index>33:#nonstandard consonants
                output_char=character#reprint char
            else:
                output_char=chars_Grantha["consonants"][index]

        #Vowels
        elif character in chars_Sinhala["vowels"]:
            index=chars_Sinhala["vowels"].index(character)
            if index==13:#long e
                output_char=chars_Grantha["vowels"][9]#print regular e
            elif index==14:#long o
                output_char=chars_Grantha["vowels"][11]#print regular o
            elif index>14:
                output_char=character#reprint char
            else:
                output_char=chars_Grantha["vowels"][index]

        #Independent Vowels
        elif character in chars_Sinhala["vowels_ind"]:
            index=chars_Sinhala["vowels_ind"].index(character)
            if index==14:#long e
                output_char=chars_Grantha["vowels_ind"][10]#print regular e
            elif index==15:#long o
                output_char=chars_Grantha["vowels_ind"][12]#print regular o
            elif index>15:
                output_char=character#reprint char
            else:
                output_char=chars_Grantha["vowels_ind"][index]

        #Anusvara
        elif character==chars_Sinhala["anusvara"]:
            output_char=chars_Grantha["anusvara"][0]

        #Candrabindu
        elif character==chars_Sinhala["candrabindu"]:
            output_char=chars_Grantha["candrabindu"]

        #Visarga
        elif character==chars_Sinhala["visarga"]:
            output_char=chars_Grantha["visarga"]

        #Virama
        elif character==chars_Sinhala["virama"]:
            output_char=chars_Grantha["virama"]

        #Danda
        elif character==chars_Sinhala["danda"]:
            output_char=chars_Devanagari["danda"][0]#Grantha uses Devanagari danda

        #Digits
        elif character in chars_Sinhala["digits"]:
            index=chars_Sinhala["digits"].index(character)
            output_char=chars_Tamil["digits"][index]#Grantha uses Tamil digits
        elif character in digits_Latin:#Sinhala normally uses Latin digits
            index=digits_Latin.index(character)
            output_char=chars_Tamil["digits"][index]#Grantha uses Tamil digits

        #Other Characters
        elif character in sinhala_archaic_numbers:
            index=sinhala_archaic_numbers.index(character)
            if index>8:
                output_char=character#reprint char
            else:#digits 1-9
                output_char=chars_Tamil["digits"][index+1]
        elif character=='.':#modern Sinhala uses regular period
            if char_next=='.':
                output_char=chars_Devanagari["danda"][1]#double danda
            else:
                output_char=chars_Devanagari["danda"][0]
        elif character==zwj:
            output_char=''#Don't print anything
        else:
            output_char=character

        output=output+output_char

    #Output
    return output