'''
khmer.py
handles conversion with Khmer script as input
Khmer script used from 611 to the present in Cambodia to write Khmer language. Evolved from Brahmi script.
Check for errors into Thai conversion (there are some)
'''

from charsets import chars_Khmer, chars_Brahmi, chars_Thai
from thai import is_Th_digraph

#Functions
def to_Br(text):
    #Declaration
    output=""#Output text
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
        #print("character=",character)
        #print("i=",i)

        #Consonants
        if character in chars_Khmer["consonants"]:
            index=chars_Khmer["consonants"].index(character)
            output_char=chars_Brahmi["consonants"][index]

        #Vowels
        elif character in chars_Khmer["vowels"]:
            index=chars_Khmer["vowels"].index(character)
            if index>8:#Extra Khmer-only vowels
                output_char=character#Reprint
            elif index>=5 and index<=8:
                output_char=chars_Brahmi["vowels"][index+4]#offset index
            else:
                output_char=chars_Brahmi["vowels"][index]

        #Independent Vowels
        elif character in chars_Khmer["vowels_ind"]:
            index=chars_Khmer["vowels_ind"].index(character)
            if index>15:#Extra Khmer-only independent vowels
                output_char=character#reprint
            elif index==0 or index==15:#a
                if char_next==chars_Khmer["vowels"][0]:#If -aa is next
                    #print("char_next=",char_next)
                    output_char=chars_Brahmi["vowels_ind"][1]#Independent aa
                    skip_count=1#Increment i
                    #print("Increment")
                else:
                    output_char=chars_Brahmi["vowels_ind"][0]#Independent a
            elif index==14:#alternate o
                output_char=chars_Brahmi["vowels_ind"][12]
            elif index>=6 and index<=9:#r, rr, l, ll
                if char_prev==chars_Khmer["virama"][0]:#If virama came previously
                    output=output[:-1]#remove last char from output
                    output_char=chars_Brahmi["vowels"][index-1]
                else:
                    output_char=chars_Brahmi["vowels_ind"][index]
            else:
                output_char=chars_Brahmi["vowels_ind"][index]

        #Anusvara
        elif character==chars_Khmer["anusvara"]:
            output_char=chars_Brahmi["anusvara"]

        #Visarga
        elif character==chars_Khmer["visarga"]:
            output_char=chars_Brahmi["visarga"]

        #Virama
        elif character in chars_Khmer["virama"]:
            output_char=chars_Brahmi["virama"]

        #Danda
        elif character in chars_Khmer["danda"]:
            index=chars_Khmer["danda"].index(character)
            output_char=chars_Brahmi["danda"][index]

        #Punctuation
        elif character in chars_Khmer["punctuation"]:
            index=chars_Khmer["punctuation"].index(character)
            if index==0:#Colon
                output_char=':'
            else:
                output_char=character#reprint

        #Digits
        elif character in chars_Khmer["digits"]:
            index=chars_Khmer["digits"].index(character)
            output_char=chars_Brahmi["digits"][index]

        #Diacritics
        elif character in chars_Khmer["diacritics"]:
            index=chars_Khmer["diacritics"].index(character)
            if index==4:#repha
                char_last=output[-1]#Get last char
                output=output[:-1]#remove last char
                output=output+chars_Brahmi["consonants"][26]+chars_Brahmi["virama"]#add ra and virama
                output_char=char_last#Put last char at the end
            else:
                output_char=''#don't print anything

        #All others
        else:
            output_char=character#reprint

        output=output+output_char
        char_prev=character#Previous Khmer char

    #Output
    return output

def to_Th(text,mode="Sanskrit"):#Convert to Thai script
    #Declaration
    output=""
    skip_count=0
    char_prev_Th=''
    char_prev_Th_2=''
    char_prev_Th_3=''
    char_prev_Th_4=''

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

        #consonants
        if character in chars_Khmer["consonants"]:
            index=chars_Khmer["consonants"].index(character)
            output_char=chars_Thai["consonants"][index]

        #vowels
        elif character in chars_Khmer["vowels"]:
            index=chars_Khmer["vowels"].index(character)
            if index==0:#aa
                if char_next==chars_Khmer["anusvara"]:#am
                    output_char=chars_Thai["vowels"][11]
                    skip_count+=1
                else:
                    output_char=chars_Thai["vowels"][index]
            elif index>=5 and index<=8:#Thai visual order vowels (e, ai, o, au)
                if char_prev_Th_2 in chars_Thai["virama"]:#if 2nd previous char is virama
                    if is_Th_digraph(char_prev_Th_4,char_prev_Th_3,char_prev_Th):#If consonant cluster is a digraph
                        popped=output[-3:]#Pop last 3 chars
                        output=output[:-3]
                    else:
                        popped=output[-1]
                        output=output[:-1]#pop last char
                elif char_prev_Th in chars_Thai["consonants"]:
                    popped=output[-1]
                    output=output[:-1]#pop last char
                else:
                    popped=''

                if index==8:#au (digraph)
                    output_char=chars_Thai["vowels"][5]+popped+chars_Thai["vowels"][0]#e+popped+a
                else:
                    output_char=chars_Thai["vowels"][index]+popped
            else:
                output_char=chars_Thai["vowels"][index]

        #independent vowels
        elif character in chars_Khmer["vowels_ind"]:
            index=chars_Khmer["vowels_ind"].index(character)
            if index==0 or index==15:#a
                output_char=chars_Thai["vowels_ind"][0]
            elif index>=1 and index<=5:#aa, i, ii, u, uu
                output_char=chars_Thai["vowels_ind"][0]+chars_Thai["vowels"][index-1]
            elif index==6:#r
                output_char=chars_Thai["vowels_ind"][1]
            elif index==7:#rr
                output_char=chars_Thai["vowels_ind"][1]+chars_Thai["vowels"][14]
            elif index==8:#l
                output_char=chars_Thai["vowels_ind"][2]
            elif index==9:#ll
                output_char=chars_Thai["vowels_ind"][2]+chars_Thai["vowels"][14]
            elif index>=10 and index<=11:#e, ai
                output_char=chars_Thai["vowels"][index-5]+chars_Thai["vowels_ind"][0]
            elif index==12 or index==14:#o
                output_char=chars_Thai["vowels"][7]+chars_Thai["vowels_ind"][0]
            elif index==13:#au
                output_char=chars_Thai["vowels"][5]+chars_Thai["vowels_ind"][0]+chars_Thai["vowels"][0]
            else:
                output_char=character
                
        #anusvara
        elif character==chars_Khmer["anusvara"]:
            if char_prev_Th==chars_Thai["vowels"][0]:#if previous char is aa
                output=output[:-1]#pop last char
                output_char=chars_Thai["vowels"][11]#am
            else:
                output_char=chars_Thai["anusvara"]

        #visarga
        elif character==chars_Khmer["visarga"]:
            output_char=chars_Thai["visarga"]

        #virama
        elif character in chars_Khmer["virama"]:
            if mode=="Thai":#Thai orthography
                continue#Don't print virama (should we double ra here?)
            elif mode=="Sajjhaya":#Sajjhaya orthography
                output_char=chars_Thai["virama"][1]#print yamakkhan
            else:
                output_char=chars_Thai["virama"][0]#normal virama

        #danda
        elif character in chars_Khmer["danda"]:
            index=chars_Khmer["danda"].index(character)
            output_char=chars_Thai["danda"][index]

        #puncuation
        elif character in chars_Khmer["punctuation"]:
            index=chars_Khmer["punctuation"].index(character)
            if index==0:#colon
                output_char=':'
            elif index==1:#reduplication sign
                output_char=chars_Thai["punctuation"][1]
            elif index==3:#chicken eye
                output_char=chars_Thai["punctuation"][2]
            elif index==4:#cow urine
                output_char=chars_Thai["punctuation"][3]
            else:
                output_char=character

        #digits
        elif character in chars_Khmer["digits"]:
            index=chars_Khmer["digits"].index(character)
            output_char=chars_Thai["digits"][index]

        #diacritics
        elif character in chars_Khmer["diacritics"]:
            index=chars_Khmer["diacritics"].index(character)
            if index==3:
                output_char=chars_Thai["diacritics"][1]
            elif index==4:#repha
                char_last=output[-1]#Get last char
                output=output[:-1]#remove last char
                if mode=="Thai":#Thai orthography
                    output=output+chars_Thai["consonants"][26]+chars_Thai["consonants"][26]#add ra twice
                elif mode=="Sajjhaya":#Sajjhaya orthography
                    output=output+chars_Thai["consonants"][26]+chars_Thai["virama"][1]#add ra and yamakkhan
                else:
                    output=output+chars_Thai["consonants"][26]+chars_Thai["virama"][0]#add ra and virama
                output_char=char_last#Put last char at the end
            elif index==5:
                output_char=chars_Thai["diacritics"][5]
            elif index==6:
                output_char=chars_Thai["diactitics"][4]
            else:
                output_char=character

        #other chars
        else:
            output_char=character

        output=output+output_char
        char_prev_Th_4=char_prev_Th_3
        char_prev_Th_3=char_prev_Th_2
        char_prev_Th_2=char_prev_Th
        char_prev_Th=output_char#update previous Thai chars

    #Output
    return output