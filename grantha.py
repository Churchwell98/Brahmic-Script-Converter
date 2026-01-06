'''
grantha.py
Handles conversion with Grantha script as input
Sinhala script used from the 7th century to the present. Evolved from Brahmi.
'''

from charsets import chars_Grantha, chars_Brahmi, chars_Devanagari, chars_Tamil, chars_Sinhala, digits_Latin

#Functions
def to_Br(text):#convert to Brahmi script
    #Declaration
    output=""

    #Processing
    for character in text:
        #Consonants
        if character in chars_Grantha["consonants"]:
            index=chars_Grantha["consonants"].index(character)
            output_char=chars_Brahmi["consonants"][index]

        #Vowels
        elif character in chars_Grantha["vowels"]:
            index=chars_Grantha["vowels"].index(character)
            if index==13:#au length mark
                output_char=chars_Brahmi["vowels"][12]#print au?
            else:
                output_char=chars_Brahmi["vowels"][index]

        #Independent Vowels
        elif character in chars_Grantha["vowels_ind"]:
            index=chars_Grantha["vowels_ind"].index(character)
            output_char=chars_Brahmi["vowels_ind"][index]

        #Anusvara
        elif character in chars_Grantha["anusvara"]:
            output_char=chars_Brahmi["anusvara"]

        #Candrabindu
        elif character==chars_Grantha["candrabindu"]:
            output_char=chars_Brahmi["candrabindu"]

        #Visarga
        elif character==chars_Grantha["visarga"]:
            output_char=chars_Brahmi["visarga"]

        #Virama
        elif character==chars_Grantha["virama"]:
            output_char=chars_Brahmi["virama"]

        #Nukta
        elif character==chars_Grantha["nukta"]:#Used mainly to represent Old Tamil letters
            if char_prev_Br==chars_Brahmi["consonants"][32]:#lla
                output=output[:-1]#pop last char
                output_char=chars_Brahmi["extra"][2]#Old Tamil llla
            elif char_prev_Br==chars_Brahmi["consonants"][26]:#ra
                output=output[:-1]#pop last char
                output_char=chars_Brahmi["extra"][3]#Old Tamil rra
            elif char_prev_Br==chars_Brahmi["consonants"][19]:#nna
                output=output[:-1]#pop last char
                output_char=chars_Brahmi["extra"][4]#Old Tamil nnna
    
        #Diacritics
        elif character in chars_Grantha["diacritics"]:
            print(f"Invalid (diacritic found): {character}")#Print error message and ignore char

        #All other characters
        elif character in chars_Devanagari["danda"]:#Grantha uses Devanagari danda
            index=chars_Devanagari["danda"].index(character)
            output_char=chars_Brahmi["danda"][index]
        elif character in chars_Tamil["digits"]:#Grantha uses Tamil digits
            index=chars_Tamil["digits"].index(character)
            output_char=chars_Brahmi["digits"][index]
        else:
            output_char=character#reuse char

        output=output+output_char
        char_prev_Br=output_char#Update previous Brahmi char

    #Output
    return output

def to_Sin(text,old_orthography=False,dandas=False):#converts to Sinhala script
    #Declaration
    output=""
    zwj='\u200D'#Zero Width Joiner

    #Processing
    for i, character in enumerate(text):
        #Next chars
        if i<len(text)-1:
            char_next=text[i+1]
        else:
            char_next=''

        #consonants
        if character in chars_Grantha["consonants"]:
            index=chars_Grantha["consonants"].index(character)
            output_char=chars_Sinhala["consonants"][index]

        #vowels
        elif character in chars_Grantha["vowels"]:
            index=chars_Grantha["vowels"].index(character)
            if index==13:#au length mark
                output_char=chars_Sinhala["vowels"][12]
            else:
                output_char=chars_Sinhala["vowels"][index]

        #independent vowels
        elif character in chars_Grantha["vowels_ind"]:
            index=chars_Grantha["vowels_ind"].index(character)
            output_char=chars_Sinhala["vowels_ind"][index]

        #anusvara
        elif character in chars_Grantha["anusvara"]:
            output_char=chars_Sinhala["anusvara"]

        #candrabindu
        elif character==chars_Grantha["candrabindu"]:
            output_char=chars_Sinhala["candrabindu"]

        #visarga
        elif character==chars_Grantha["visarga"]:
            output_char=chars_Sinhala["visarga"]

        #virama
        elif character==chars_Grantha["virama"]:
            if (old_orthography#All conjuncts are formed (customary in ancient times)
                or (char_prev_Sin==chars_Sinhala["consonants"][0] and char_next==chars_Grantha["consonants"][30])#kssa
                or char_next==chars_Grantha["consonants"][25]#ya
                or char_next==chars_Grantha["consonants"][26]#ra
                ):
                output_char=chars_Sinhala["virama"]+zwj
            else:
                output_char=chars_Sinhala["virama"]
                
        #nukta
        elif character==chars_Grantha["nukta"]:
            print(f"Invalid (diacritic found): {character}")#Print error message and ignore char

        #diacritics
        elif character in chars_Grantha["diacritics"]:
            print(f"Invalid (diacritic found): {character}")#Print error message and ignore char

        #all other characters
        elif character in chars_Devanagari["danda"]:#Grantha uses Devanagari danda
            index=chars_Devanagari["danda"].index(character)
            if dandas:
                output_char=character#Reuse Devanagari dandas
            else:#Modern Sinhala uses regular period
                if index==1:#double danda
                    output_char='..'
                else:
                    output_char='.'
        elif character in chars_Tamil["digits"]:#Grantha uses Tamil digits
            index=chars_Tamil["digits"].index(character)
            if old_orthography:
                output_char=chars_Sinhala["digits"][index]#Use Sinhala digits
            else:
                output_char=digits_Latin[index]#Sinhala uses Latin digits normally
        else:
            output_char=character

        output=output+output_char
        char_prev_Sin=output_char#Update previous Sinhala char

    #Output
    return output