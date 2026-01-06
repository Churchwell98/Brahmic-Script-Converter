'''
devanagari.py
Handles conversion with Devanagari script as input
Created 10/2/2025
Devanagari has been used in India since the 11th century. Used for Sanskrit, Pali, Hindi, and other languages.
'''

from charsets import chars_Devanagari, chars_Devanagari_Extended, chars_Siddham

#Functions
def to_Si(text):#Converts to Siddham script
    #Declaration
    output=""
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
        if character in chars_Devanagari["consonants"]:
            index=chars_Devanagari["consonants"].index(character)
            if index==33:#lla
                output_char=chars_Siddham["consonants"][27]+chars_Siddham["nukta"]#la+nukta
            elif index==34:#nnna
                output_char=chars_Siddham["consonants"][19]+chars_Siddham["nukta"]#na+nukta
            elif index==35:#rra
                output_char=chars_Siddham["consonants"][26]+chars_Siddham["nukta"]#ra+nukta
            elif index==36:#llla
                output_char=chars_Siddham["consonants"][27]+chars_Siddham["nukta"]+chars_Siddham["nukta"]#la+nukta+nukta
            elif index>=37 and index<=39:#qa, khha, ghha
                output_char=chars_Siddham["consonants"][index-37]+chars_Siddham["nukta"]#+nukta
            elif index==40:#za
                output_char=chars_Siddham["consonants"][7]+chars_Siddham["nukta"]#ja+nukta
            elif index>=41 and index<=41:#dddha, rha
                output_char=chars_Siddham["consonants"][index-29]+chars_Siddham["nukta"]#+nukta
            elif index==43:#fa
                output_char=chars_Siddham["consonants"][21]+chars_Siddham["nukta"]#pa+nukta
            elif index==44:#yya
                output_char=chars_Siddham["consonants"][25]+chars_Siddham["nukta"]#ya+nukta
            elif index==45:#Marwari dda
                output_char=chars_Siddham["consonants"][12]#dda
            elif index>45:
                output_char=character#reprint char
            else:
                output_char=chars_Siddham["consonants"][index]

        #Vowels
        elif character in chars_Devanagari["vowels"]:
            index=chars_Devanagari["vowels"].index(character)
            if index>=7 and index<=8:#l or ll
                output_char=chars_Siddham["virama"]+chars_Siddham["vowels_ind"][index+1]
            elif index>=9 and index<=12:
                output_char=chars_Siddham["vowels"][index-2]
            elif index>=13 and index<=18:
                output_char=character#reuse char
            elif index==19:#Pristhamatra e
                if char_next==chars_Devanagari["vowels"][9]:#e
                    output_char=chars_Siddham["vowels"][8]#ai
                    skip_count=1
                elif char_next==chars_Devanagari["vowels"][0]:#aa
                    output_char=chars_Siddham["vowels"][9]#o
                    skip_count=1
                elif char_next==chars_Devanagari["vowels"][11]:#o
                    output_char=chars_Siddham["vowels"][10]#au
                    skip_count=1
                else:
                    output_char=chars_Siddham["vowels"][7]#e
            elif index>19:
                output_char=character#reuse char
            else:
                output_char=chars_Siddham["vowels"][index]

        #Independent Vowels
        elif character in chars_Devanagari["vowels_ind"]:
            index=chars_Devanagari["vowels_ind"].index(character)
            if index>14:
                output_char=character#reuse char
            else:
                output_char=chars_Siddham["vowels_ind"][index]

        #Anusvara
        elif character==chars_Devanagari["anusvara"]:
            output_char=chars_Siddham["anusvara"]

        #Candrabindu
        elif character in chars_Devanagari["candrabindu"]:
            output_char=chars_Siddham["candrabindu"]

        #Visarga
        elif character==chars_Devanagari["visarga"]:
            output_char=chars_Siddham["visarga"]

        #Virama
        elif character==chars_Devanagari["virama"]:
            output_char=chars_Siddham["virama"]

        #Nukta
        elif character==chars_Devanagari["nukta"]:
            output_char=chars_Siddham["nukta"]

        #Danda
        elif character in chars_Devanagari["danda"]:
            index=chars_Devanagari["danda"].index(character)
            output_char=chars_Siddham["danda"][index]

        #Digits
        elif character in chars_Devanagari["digits"]:
            index=chars_Devanagari["digits"].index(character)
            output_char=str(index)

        #Devanagari Extended Characters
        elif character in chars_Devanagari_Extended:
            index=chars_Devanagari_Extended.index(character)
            if index==27:#Siddham
                output_char=chars_Siddham["punctuation"][0]
            else:
                output_char=character#reuse char

        #All other characters
        else:
            output_char=character#Reuse char

        output=output+output_char

    #Output
    return output