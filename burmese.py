'''
burmese.py
handles conversion with Burmese script as input
Burmese script used since 7th century in Myanmar. Evolved from Brahmi
'''

from charsets import chars_Burmese, myanmar_extendedA, myanmar_extendedB, chars_Brahmi

#Functions
def to_Br(text):
    #declaration
    output=""
    skip_count=0

    #processing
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
        if i<len(text)-2:
            char_next2=text[i+2]
        else:
            char_next2=''

        #consonants
        if character in chars_Burmese["consonants"]:
            index=chars_Burmese["consonants"].index(character)
            if index==34:#double nya
                output_char=chars_Brahmi["consonants"][9]+chars_Brahmi["virama"]+chars_Brahmi["consonants"][9]
            elif index==35:#great sa
                output_char=chars_Brahmi["consonants"][31]+chars_Brahmi["virama"]+chars_Brahmi["consonants"][31]
            elif index==36:#Mon nga
                output_char=chars_Brahmi["consonants"][4]
            elif index==37:#Mon jha
                output_char=chars_Brahmi["consonants"][8]
            elif index==38:#Mon bba
                output_char=chars_Brahmi["consonants"][22]+chars_Brahmi["virama"]+chars_Brahmi["consonants"][22]#double ba?
            elif index==39:#Mon bbe
                output_char=chars_Brahmi["consonants"][22]+chars_Brahmi["virama"]+chars_Brahmi["consonants"][22]+chars_Brahmi["vowels"][9]#bbe?
            elif index==40:#Sgaw Karen sha
                output_char=chars_Brahmi["consonants"][29]
            elif index==41:#Western Pwo Karen tha
                output_char=chars_Brahmi["consonants"][16]
            elif index==42:#Western Pwo Karen pwa
                output_char=chars_Brahmi["consonants"][16]+chars_Brahmi["virama"]+chars_Brahmi["consonants"][28]
            elif index==43:#Eastern Pwo Karen ghwa
                output_char=chars_Brahmi["consonants"][3]+chars_Brahmi["virama"]+chars_Brahmi["consonants"][28]
            elif index==44:#Eastern Pwo Karen nna
                output_char=chars_Brahmi["consonants"][14]
            elif index==45:#Eastern Pwo Karen ywa
                output_char=chars_Brahmi["consonants"][25]+chars_Brahmi["virama"]+chars_Brahmi["consonants"][28]
            elif index>=46 and index<=48:#Shan ka, kha, ga
                output_char=chars_Brahmi["consonants"][index-46]
            elif index==49:#Shan ca
                output_char=chars_Brahmi["consonants"][5]
            elif index==50:#Shan nya
                output_char=chars_Brahmi["consonants"][9]
            elif index>=51 and index<=52:#Shan tha, da
                output_char=chars_Brahmi["consonants"][index-35]
            elif index==53:#Shan na
                output_char=chars_Brahmi["consonants"][19]
            elif index>=54 and index<=55:#Shan pha, ba
                output_char=chars_Brahmi["consonants"][index-37]
            elif index==56:#Shan ha
                output_char=chars_Brahmi["consonants"][32]
            elif index>=57 and index<=59:#Shan fa, Shan za, Rumai Palaung fa
                output_char=character#reprint char
            elif index>=60 and index<=61:#Medial ya, ra
                output_char=chars_Brahmi["virama"]+chars_Brahmi["consonants"][index-35]
            elif index==62:#Medial va
                output_char=chars_Brahmi["virama"]+chars_Brahmi["consonants"][28]
            elif index==63:#Medial ha
                output_char=chars_Brahmi["virama"]+chars_Brahmi["consonants"][32]
            elif index==64:#Mon medial na
                output_char=chars_Brahmi["virama"]+chars_Brahmi["consonants"][19]
            elif index==65:#Mon medial ma
                output_char=chars_Brahmi["virama"]+chars_Brahmi["consonants"][24]
            elif index==66:#Mon medial la
                output_char=chars_Brahmi["virama"]+chars_Brahmi["consonants"][27]
            elif index==67:#Mon medial wa
                output_char=chars_Brahmi["virama"]+chars_Brahmi["consonants"][28]
            else:
                output_char=chars_Brahmi["consonants"][index]
        elif character in myanmar_extendedA["consonants"]:
            index=myanmar_extendedA["consonants"].index(character)
            if index==0:#Khamti ga
                output_char=chars_Brahmi["consonants"][2]
            elif index>=1 and index<=9:#Khamti palatals, tta, ttha, dda, ddha
                output_char=chars_Brahmi["consonants"][index+4]
            elif index==10:#Khamti da
                output_char=chars_Brahmi["consonants"][17]
            elif index==11:#Khamti na
                output_char=chars_Brahmi["consonants"][19]
            elif index==12:#Khamti ra
                output_char=chars_Brahmi["consonants"][26]
            elif index>=13 and index<=15:#Khamti sa, ha, lla
                output_char=chars_Brahmi["consonants"][index+18]
            elif index==19:#Aiton ra
                output_char=chars_Brahmi["consonants"][26]
            elif index==20:#Shwe Palaung cha
                output_char=chars_Brahmi["consonants"][6]
            elif index==21:#Shwe Palaung sha
                output_char=chars_Brahmi["consonants"][29]
            else:
                output_char=character
        elif character in myanmar_extendedB["consonants"]:
            index=myanmar_extendedB["consonants"].index(character)
            if index==0:#Shan gha
                output_char=chars_Brahmi["consonants"][3]
            elif index==1:#Shan cha
                output_char=chars_Brahmi["consonants"][6]
            elif index==2:#Shan jha
                output_char=chars_Brahmi["consonants"][8]
            elif index==3:#Shan nna
                output_char=chars_Brahmi["consonants"][14]
            elif index==4:#Shan bha
                output_char=chars_Brahmi["consonants"][23]
            elif index>=5 and index<=6:#Tai Laing ga, gha
                output_char=chars_Brahmi["consonants"][index-3]
            elif index>=7 and index<=9:#Tai Laing ja, jha, nya
                output_char=chars_Brahmi["consonants"][index]
            elif index>=10 and index<=12:#Tai Laing dda, ddha, nna
                output_char=chars_Brahmi["consonants"][index+2]
            elif index>=13 and index<=14:#Tai Laing da, dha
                output_char=chars_Brahmi["consonants"][index+4]
            elif index>=15 and index<=16:#Tai Laing ba, bha
                output_char=chars_Brahmi["consonants"][index+7]
            elif index==17:#Tai Laing lla
                output_char=chars_Brahmi["consonants"][33]
            else:
                output_char=character

        #vowels
        elif character in chars_Burmese["vowels"]:
            index=chars_Burmese["vowels"].index(character)
            if index==9:#e
                if char_next==chars_Burmese["vowels"][0] or char_next==chars_Burmese["vowels"][11]:#aa or tall aa
                    if char_next2==chars_Burmese["virama"][1]:#asat
                        output_char=chars_Brahmi["vowels"][12]#au
                        skip_count+=2
                    else:
                        output_char=chars_Brahmi["vowels"][11]#o
                        skip_count+=1
                else:
                    output_char=chars_Brahmi["vowels"][index]#e
            elif index==11:#tall aa
                output_char=chars_Brahmi["vowels"][0]
            elif index==12:#Mon ii
                output_char=chars_Brahmi["vowels"][2]
            elif index==13:#Mon o
                output_char=chars_Brahmi["vowels"][11]
            elif index>=14 and index<=17:#e above, Sgaw Karen eu, Western Pwo Karen eu, Western Pwo Karen ue
                print(f"Invalid vowel: {character}")
                output_char=character
            elif index==18:#Geba Karen i
                output_char=chars_Brahmi["vowels"][1]
            elif index==19:#Kayah u
                output_char=chars_Brahmi["vowels"][3]
            elif index>=20 and index<=21:#Kayah ee and oe
                print(f"Invalid vowel: {character}")
                output_char=character
            elif index==22:#Shan aa
                output_char=chars_Brahmi["vowels"][0]
            elif index>=23 and index<=26:#Shan ee, Shan e above, Shan final y, Aiton a
                print(f"Invalid vowel: {character}")
                output_char=character
            elif index==27:#Aiton ai
                output_char=chars_Brahmi["vowels"][10]
            else:
                output_char=chars_Brahmi["vowels"][index]
                       
        #independent vowels
        elif character in chars_Burmese["vowels_ind"]:
            index=chars_Burmese["vowels_ind"].index(character)
            if index==0 or index==12:#a
                if char_next==chars_Burmese["vowels"][0] or char_next==chars_Burmese["vowels"][22]:#aa or Shan aa
                    output_char=chars_Brahmi["vowels_ind"][1]#aa
                    skip_count+=1
                elif char_next==chars_Burmese["vowels"][10]:#ai
                    output_char=chars_Brahmi["vowels_ind"][11]#ai
                    skip_count+=1
                else:
                    output_char=chars_Brahmi["vowels_ind"][0]#a
            elif index>=10 and index<=11:#o, au
                output_char=chars_Brahmi["vowels_ind"][index+2]
            elif index==13:#Mon e
                output_char=chars_Brahmi["vowels_ind"][10]
            else:
                output_char=chars_Brahmi["vowels_ind"][index+1]
    
        #anusvara
        elif character==chars_Burmese["anusvara"]:
            output_char=chars_Brahmi["anusvara"]

        #visarga
        elif character==chars_Burmese["visarga"]:
            output_char=chars_Brahmi["visarga"]

        #virama
        elif character in chars_Burmese["virama"]:
            output_char=chars_Brahmi["virama"]
            if (char_prev_Br==chars_Brahmi["consonants"][4] or char_prev_Br==chars_Brahmi["consonants"][26]) and char_next==chars_Burmese["virama"][0]:
                skip_count+=1#Skip next virama

        #danda
        elif character in chars_Burmese["danda"]:
            index=chars_Burmese["danda"].index(character)
            output_char=chars_Brahmi["danda"][index]

        #digits
        elif character in chars_Burmese["digits"]:
            index=chars_Burmese["digits"].index(character)
            if index>9:#Shan digits
                output_char=chars_Brahmi["digits"][index-10]
            else:
                output_char=chars_Brahmi["digits"][index]
        elif character in myanmar_extendedB["digits"]:#Tai Laing digits
            index=myanmar_extendedB["digits"].index(character)
            output_char=chars_Brahmi["digits"][index]

        #diacritics
        elif character in chars_Burmese["diacritics"] or character in myanmar_extendedA["diacritics"] or character in myanmar_extendedB["diacritics"]:
            print(f"Invalid character: {character}")
            output_char=character

        #All other characters
        else:
            output_char=character#Reprint char

        output=output+output_char
        char_prev_Br=output_char

    #output
    return output