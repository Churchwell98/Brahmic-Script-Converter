'''
siddham.py
Handles conversion with Siddham script as input
'''

from charsets import digits_Latin, chars_Brahmi, chars_Siddham, chars_Devanagari, chars_Devanagari_Extended

#Functions
def to_Br(text):#converts to Brahmi script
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
        if character in chars_Siddham["consonants"]:
            index=chars_Siddham["consonants"].index(character)
            if index==27 and char_next==chars_Siddham["nukta"]:#lla
                output_char=chars_Brahmi["consonants"][33]
                skip_count=1#Skip nukta
            else:
                output_char=chars_Brahmi["consonants"][index]

        #Vowels
        elif character in chars_Siddham["vowels"]:
            index=chars_Siddham["vowels"].index(character)
            if index>=7 and index<=10:
                output_char=chars_Brahmi["vowels"][index+2]
            elif index==11:#alternate u
                output_char=chars_Brahmi["vowels"][3]
            elif index==12:#alternate uu
                output_char=chars_Brahmi["vowels"][4]
            else:
                output_char=chars_Brahmi["vowels"][index]

        #Independent Vowels
        elif character in chars_Siddham["vowels_ind"]:
            index=chars_Siddham["vowels_ind"].index(character)
            if index==15 or index==16:#Alternate i
                output_char=chars_Brahmi["vowels_ind"][2]
            elif index==17:#alternate ii
                output_char=chars_Brahmi["vowels_ind"][3]
            elif index==18:#alternate u
                output_char=chars_Brahmi["vowels_ind"][4]
            else:
                output_char=chars_Brahmi["vowels_ind"][index]

        #Anusvara
        elif character==chars_Siddham["anusvara"]:
            output_char=chars_Brahmi["anusvara"]

        #Candrabindu
        elif character==chars_Siddham["candrabindu"]:
            output_char=chars_Brahmi["candrabindu"]

        #Visarga
        elif character==chars_Siddham["visarga"]:
            output_char=chars_Brahmi["visarga"]

        #Virama
        elif character==chars_Siddham["virama"]:
            output_char=chars_Brahmi["virama"]

        #Danda
        elif character in chars_Siddham["danda"]:
            index=chars_Siddham["danda"].index(character)
            output_char=chars_Brahmi["danda"][index]

        #Digits
        elif character in digits_Latin:#Siddham uses Latin digits
            index=digits_Latin.index(character)
            output_char=chars_Brahmi["digits"][index]

        #All other characters
        else:
            output_char=character#Reuse char

        output=output+output_char

    #Output
    return output

def to_De(text):#Converts to Devanagari script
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
        if character in chars_Siddham["consonants"]:
            index=chars_Siddham["consonants"].index(character)
            if index==27 and char_next==chars_Siddham["nukta"]:#lla
                output_char=chars_Devanagari["consonants"][33]
                skip_count=1#Skip nukta
            else:
                output_char=chars_Devanagari["consonants"][index]

        #Vowels
        elif character in chars_Siddham["vowels"]:
            index=chars_Siddham["vowels"].index(character)
            if index>=7 and index<=10:
                output_char=chars_Devanagari["vowels"][index+2]
            elif index==11:#alternate u
                output_char=chars_Devanagari["vowels"][3]
            elif index==12:#alternate uu
                output_char=chars_Devanagari["vowels"][4]
            else:
                output_char=chars_Devanagari["vowels"][index]

        #Independent Vowels
        elif character in chars_Siddham["vowels_ind"]:
            index=chars_Siddham["vowels_ind"].index(character)
            if index==15 or index==16:#Alternate i
                output_char=chars_Devanagari["vowels_ind"][2]
            elif index==17:#alternate ii
                output_char=chars_Devanagari["vowels_ind"][3]
            elif index==18:#alternate u
                output_char=chars_Devanagari["vowels_ind"][4]
            else:
                output_char=chars_Devanagari["vowels_ind"][index]

        #Anusvara
        elif character==chars_Siddham["anusvara"]:
            output_char=chars_Devanagari["anusvara"]

        #Candrabindu
        elif character==chars_Siddham["candrabindu"]:
            output_char=chars_Devanagari["candrabindu"][0]

        #Visarga
        elif character==chars_Siddham["visarga"]:
            output_char=chars_Devanagari["visarga"]

        #Virama
        elif character==chars_Siddham["virama"]:
            output_char=chars_Devanagari["virama"]

        #Nukta
        elif character==chars_Siddham["nukta"]:
            output_char=chars_Devanagari["nukta"]

        #Danda
        elif character in chars_Siddham["danda"]:
            index=chars_Siddham["danda"].index(character)
            output_char=chars_Devanagari["danda"][index]

        #Punctuation
        elif character in chars_Siddham["punctuation"]:
            index=chars_Siddham["punctuation"].index(character)
            if index==0:#Siddham sign
                output_char=chars_Devanagari_Extended[27]
            else:
                output_char=character#reuse char
                
        #Digits
        elif character in digits_Latin:#Siddham uses Latin digits
            index=digits_Latin.index(character)
            output_char=chars_Devanagari["digits"][index]

        #All other characters
        else:
            output_char=character#Reuse char

        output=output+output_char
    
    #Output
    return output