'''
brahmi.py
Handles conversion with Brahmi script as input
'''

from charsets import chars_Brahmi, chars_Grantha, chars_Khmer, chars_Siddham, chars_Devanagari, chars_Tamil, chars_Burmese, digits_Latin

#Global variables
debug=False

#Functions
def is_top_vowel(vowel):#Determines if a vowel is a top vowel
    if vowel==chars_Brahmi["vowels"][1] or vowel==chars_Brahmi["vowels"][2]:#i or ii
        return True
    elif vowel==chars_Brahmi["anusvara"] or vowel==chars_Brahmi["candrabindu"]:
        return True
    else:
        return False
    
def to_Bu(text,mode="Sanskrit",kinzi=True):#Converts to Burmese script (add other modes later)
    '''
    Docstring for to_Bu
    
    :param text: string
    :param mode: string representing the language mode, which affects the characters used
    :param kinzi: bool that determines whether kinzi and repha are formed from conjuncts beginning with nga or ra
    '''
    def tall_aa_Bu(consonant):#determines if a consonant should be followed by tall aa according to Burmese orthography
        index=chars_Burmese["consonants"].index(consonant)
        if (index==1#kha
            or index==2#ga
            or index==4#nga
            or index==17#da
            or index==20#pa
            or index==28#wa
        ):
            return True
        else:
            return False

    #Declaration
    output=""
    skip_count=0
    char_prev_Bu=''
    char_prev_Bu2=''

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
        if character in chars_Brahmi["consonants"]:
            index=chars_Brahmi["consonants"].index(character)
            if index==9 and char_prev_Bu==chars_Burmese["virama"][0] and char_prev_Bu2==chars_Burmese["consonants"][9]:#double nya
                output=output[:-2]#Pop last 2 chars
                output_char=chars_Burmese["consonants"][34]#print nnya
            elif index>=25 and index<=26 and char_prev_Bu==chars_Burmese["virama"][0]:#ya or ra after virama
                output=output[:-1]#Pop last char
                output_char=chars_Burmese["consonants"][index+35]#print medial ya or ra
            elif index==28 and char_prev_Bu==chars_Burmese["virama"][0]:#va after virama
                output=output[:-1]#Pop last char
                output_char=chars_Burmese["consonants"][62]#print medial va
            elif index==31 and char_prev_Bu==chars_Burmese["virama"][0] and char_prev_Bu2==chars_Burmese["consonants"][31]:#double sa
                output=output[:-2]#Pop last 2 chars
                output_char=chars_Burmese["consonants"][35]#print great sa
            elif index==32 and char_prev_Bu==chars_Burmese["virama"][0]:#ha after virama
                output=output[:-1]#Pop last char
                output_char=chars_Burmese["consonants"][63]#print medial ha
            else:
                output_char=chars_Burmese["consonants"][index]
                
        #Vowels
        elif character in chars_Brahmi["vowels"]:
            index=chars_Brahmi["vowels"].index(character)
            if index==0:#aa
                if tall_aa_Bu(char_prev_Bu):
                    output_char=chars_Burmese["vowels"][11]#tall aa
                else:
                    output_char=chars_Burmese["vowels"][index]#regular aa
            elif index==11:#o
                if tall_aa_Bu(char_prev_Bu):
                    output_char=chars_Burmese["vowels"][9]+chars_Burmese["vowels"][11]#e + tall aa
                else:
                    output_char=chars_Burmese["vowels"][9]+chars_Burmese["vowels"][0]#e + aa
            elif index==12:#au
                if tall_aa_Bu(char_prev_Bu):
                    output_char=chars_Burmese["vowels"][9]+chars_Burmese["vowels"][11]+chars_Burmese["virama"][1]#e + tall aa + asat
                else:
                    output_char=chars_Burmese["vowels"][9]+chars_Burmese["vowels"][0]+chars_Burmese["virama"][1]#e + aa + asat
            else:
                output_char=chars_Burmese["vowels"][index]
        
        #Independent Vowels
        elif character in chars_Brahmi["vowels_ind"]:
            index=chars_Brahmi["vowels_ind"].index(character)
            if index==1:#aa
                output_char=chars_Burmese["vowels_ind"][0]+chars_Burmese["vowels"][0]#Burmese lacks independent aa
            elif index>=2 and index<=10:
                output_char=chars_Burmese["vowels_ind"][index-1]
            elif index==11:#ai
                output_char=chars_Burmese["vowels_ind"][0]+chars_Burmese["vowels"][10]#lacks independent ai (except for Mon)
            elif index>=12 and index<=13:#o, au
                output_char=chars_Burmese["vowels_ind"][index-2]
            else:#basically just a
                output_char=chars_Burmese["vowels_ind"][index]

        #Anusvara and candrabindu
        elif character==chars_Brahmi["anusvara"] or character==chars_Brahmi["candrabindu"]:
            output_char=chars_Burmese["anusvara"]

        #Visarga
        elif character==chars_Brahmi["visarga"]:
            output_char=chars_Burmese["visarga"]

        #Virama
        elif character==chars_Brahmi["virama"]:
            if char_next in chars_Brahmi["consonants"]:#If next char is a consonant
                if kinzi and (char_prev_Bu==chars_Burmese["consonants"][4] or char_prev_Bu==chars_Burmese["consonants"][26]):#previous nga or ra
                    output_char=chars_Burmese["virama"][1]+chars_Burmese["virama"][0]#asat + virama
                else:
                    output_char=chars_Burmese["virama"][0]
            else:
                output_char=chars_Burmese["virama"][1]#Print asat

        #Danda
        elif character in chars_Brahmi["danda"]:
            index=chars_Brahmi["danda"].index(character)
            output_char=chars_Burmese["danda"][index]

        #Punctuation
        elif character in chars_Brahmi["punctuation"]:
            output_char=character

        #Digits
        elif character in chars_Brahmi["digits"]:
            index=chars_Brahmi["digits"].index(character)
            output_char=chars_Burmese["digits"][index]

        #All other characters
        else:
            output_char=character#reuse char

        output=output+output_char
        char_prev_Bu2=char_prev_Bu#2nd previous Burmese char
        char_prev_Bu=output_char#Previous Burmese char

    #Output
    return output

def to_Kh(text):#Converts to Khmer script
    def convert_repha_Kh(tup,consonant):#Creates proper repha sequence for Khmer
        #Get consonant index
        if consonant in tup:
            i=tup.index(consonant)
        else:
            i=-1#Error

        #Create repha sequence
        if i==-1:#Error handling
            sequence=consonant+chars_Khmer["diacritics"][4]
        else:
            sequence=chars_Khmer["consonants"][i]+chars_Khmer["diacritics"][4]

        return sequence

    #Declaration
    output=""#Output text
    skip_count=0

    #Processing
    for i, character in enumerate(text):#Iterate through text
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
        if i<len(text)-3:
            char_next3=text[i+3]
        else:
            char_next3=''
        if i<len(text)-4:
            char_next4=text[i+4]
        else:
            char_next4=''
        if i<len(text)-5:
            char_next5=text[i+5]
        else:
            char_next5=''
        if i<len(text)-6:
            char_next6=text[i+6]
        else:
            char_next6=''

        #Consonants
        if character in chars_Brahmi["consonants"]:
            #Repha handling
            if character==chars_Brahmi["consonants"][26] and char_next==chars_Brahmi["virama"]:#Repha with virama after
                if is_top_vowel(char_next3):
                    output_char=chars_Khmer["consonants"][26]#normal ra
                elif char_next2==chars_Brahmi["consonants"][25] or char_next2==chars_Brahmi["consonants"][31]:#ya or sa
                    output_char=chars_Khmer["consonants"][26]#normal ra
                elif char_next3==chars_Brahmi["virama"]:
                    if char_next4 in chars_Brahmi["consonants"]:#If it's a consonant
                        if is_top_vowel(char_next5):
                            output_char=chars_Khmer["consonants"][26]#normal ra
                        elif char_next5 in chars_Brahmi["vowels"] and is_top_vowel(char_next6):
                            output_char=chars_Khmer["consonants"][26]#normal ra
                        else:
                            output_char=convert_repha_Kh(chars_Brahmi["consonants"],char_next2)#Repha
                            skip_count=2#Increment index
                    else:
                        output_char=chars_Khmer["consonants"][26]#normal ra
                elif char_next3 in chars_Brahmi["vowels"] and is_top_vowel(char_next4):
                    output_char=chars_Khmer["consonants"][26]#normal ra
                else:
                    output_char=convert_repha_Kh(chars_Brahmi["consonants"],char_next2)#Repha
                    skip_count=2#Increment index

            else:
                index=chars_Brahmi["consonants"].index(character)#Get index of char
                output_char=chars_Khmer["consonants"][index]#Get corresponding Khmer consonant

        #Vowels
        elif character in chars_Brahmi["vowels"]:
            index=chars_Brahmi["vowels"].index(character)#Get index
            if index>=0 and index<=4:
                output_char=chars_Khmer["vowels"][index]
            elif index>=5 and index<=8:#r, rr, l, ll
                output_char=chars_Khmer["virama"][0]+chars_Khmer["vowels_ind"][index+1]
            else:#e, ai, o, au
                output_char=chars_Khmer["vowels"][index-4]
                
        #Independent Vowels
        elif character in chars_Brahmi["vowels_ind"]:
            index=chars_Brahmi["vowels_ind"].index(character)
            if index==1:#aa
                output_char=chars_Khmer["vowels_ind"][0]+chars_Khmer["vowels"][0]#Digraph
            else:
                output_char=chars_Khmer["vowels_ind"][index]
                
        #Anusvara and candrabindu
        elif character==chars_Brahmi["anusvara"] or character==chars_Brahmi["candrabindu"]:
            output_char=chars_Khmer["anusvara"]

        #Visarga
        elif character==chars_Brahmi["visarga"]:
            output_char=chars_Khmer["visarga"]

        #Virama
        elif character==chars_Brahmi["virama"]:
            if char_next in chars_Brahmi["consonants"]:#If next char is a consonant
                output_char=chars_Khmer["virama"][0]
            else:
                output_char=chars_Khmer["virama"][1]

        #Danda and other punctuation
        elif character in chars_Brahmi["danda"]:
            index=chars_Brahmi["danda"].index(character)
            output_char=chars_Khmer["danda"][index]

        #Digits
        elif character in chars_Brahmi["digits"]:
            index=chars_Brahmi["digits"].index(character)
            output_char=chars_Khmer["digits"][index]

        #All other cases
        else:
            output_char=character#Reuse char

        output=output+output_char#Append output char

    #Output
    return output

def to_Ro(text):#Converts to Roman script
    '''
    Docstring for to_Ro
    Converts to Roman script according to International Alphabet of Sanskrit Transliteration (IAST)
    Add ISO 15919 later
    :param text: input text string
    '''

    #Declaration
    output=""

    #Processing
    for character in text:
        #Consonants
        if character in chars_Brahmi["consonants"]:
            index=chars_Brahmi["consonants"].index(character)
            match index:
                #Velar
                case 0:
                    output_char='ka'
                case 1:
                    output_char='kha'
                case 2:
                    output_char='ga'
                case 3:
                    output_char='gha'
                case 4:
                    output_char='ṅa'
                
                #palatal
                case 5:
                    output_char='ca'
                case 6:
                    output_char='cha'
                case 7:
                    output_char='ja'
                case 8:
                    output_char='jha'
                case 9:
                    output_char='ña'
                
                #retroflex
                case 10:
                    output_char='ṭa'
                case 11:
                    output_char='ṭha'
                case 12:
                    output_char='ḍa'
                case 13:
                    output_char='ḍha'
                case 14:
                    output_char='ṇa'
                
                #dental
                case 15:
                    output_char='ta'
                case 16:
                    output_char='tha'
                case 17:
                    output_char='da'
                case 18:
                    output_char='dha'
                case 19:
                    output_char='na'
                
                #labial
                case 20:
                    output_char='pa'
                case 21:
                    output_char='pha'
                case 22:
                    output_char='ba'
                case 23:
                    output_char='bha'
                case 24:
                    output_char='ma'
                
                #Misselaneuous
                case 25:
                    output_char='ya'
                case 26:
                    output_char='ra'
                case 27:
                    output_char='la'
                case 28:
                    output_char='va'
                case 29:
                    output_char='śa'
                case 30:
                    output_char='ṣa'
                case 31:
                    output_char='sa'
                case 32:
                    output_char='ha'
                case 33:
                    output_char='ḻa'#Vedic (alternative is l̤a)
                case _:
                    print(f"Invalid character: {character}")
                    output_char=character#Reprint char

        #Vowels
        elif character in chars_Brahmi["vowels"]:
            index=chars_Brahmi["vowels"].index(character)
            if char_prev_Ro=='a':#Previous char was a plain consonant (this should normally be the case)
                output=output[:-1]#Pop last char
            match index:
                case 0:
                    output_char='ā'
                case 1:
                    output_char='i'
                case 2:
                    output_char='ī'
                case 3:
                    output_char='u'
                case 4:
                    output_char='ū'
                case 5:
                    output_char='ṛ'
                case 6:
                    output_char='ṝ'
                case 7:
                    output_char='ḷ'
                case 8:
                    output_char='ḹ'
                case 9:
                    output_char='e'
                case 10:
                    output_char='ai'
                case 11:
                    output_char='o'
                case 12:
                    output_char='au'
                case _:
                    print(f"Invalid character: {character}")
                    output_char='a'+character#Put the a back
                    
        #Independent Vowels
        elif character in chars_Brahmi["vowels_ind"]:
            index=chars_Brahmi["vowels_ind"].index(character)
            match index:
                case 0:
                    output_char='a'
                case 1:
                    output_char='ā'
                case 2:
                    output_char='i'
                case 3:
                    output_char='ī'
                case 4:
                    if char_prev_Ro=='a':
                        output_char='ü'#Avoids confusion with au
                    else:
                        output_char='u'
                case 5:
                    output_char='ū'
                case 6:
                    output_char='ṛ'
                case 7:
                    output_char='ṝ'
                case 8:
                    output_char='ḷ'
                case 9:
                    output_char='ḹ'
                case 10:
                    output_char='e'
                case 11:
                    output_char='ai'
                case 12:
                    output_char='o'
                case 13:
                    output_char='au'
                case _:
                    print(f"Invalid character: {character}")
                    output_char=character

        #Anusvara
        elif character==chars_Brahmi["anusvara"]:
            output_char='ṃ'#Alternatively ṁ

        #Candrabindu
        elif character==chars_Brahmi["candrabindu"]:
            output_char='m̐'#Rare or not standard in IAST (m + combining candrabindu)

        #Visarga
        elif character==chars_Brahmi["visarga"]:
            output_char='ḥ'

        #Virama
        elif character==chars_Brahmi["virama"]:
            if char_prev_Ro=='a':#Previous character should be consonant ending in a
                output=output[:-1]#Pop previous char
            output_char=''

        #Danda
        elif character in chars_Brahmi["danda"]:
            index=chars_Brahmi["danda"].index(character)
            if index==1:#Double danda
                output_char='..'
            else:
                output_char='.'

        #Digits
        elif character in chars_Brahmi["digits"]:
            index=chars_Brahmi["digits"].index(character)
            output_char=digits_Latin[index]

        #Numbers
        elif character in chars_Brahmi["numbers"]:
            index=chars_Brahmi["numbers"].index(character)
            if index<9:#1-9
                output_char=digits_Latin[index+1]
            else:
                output_char=character
                
        #Extra
        elif character in chars_Brahmi["extra"]:
            index=chars_Brahmi["extra"].index(character)
            if index==0:#Jihvamuliya
                output_char='ẖ'
            elif index==1:#Upadhmaniya
                output_char='ḫ'
            else:
                output_char=character

        #All other characters
        else:
            output_char=character#reprint char
        
        output=output+output_char
        char_prev_Ro=output[-1]

    #Output
    return output

def to_Si(text):#Converts to Siddham script
    #Declaration
    output=""

    #Processing
    for character in text:
        #Consonants
        if character in chars_Brahmi["consonants"]:
            index=chars_Brahmi["consonants"].index(character)
            if debug:
                print("character: "+character+", index: "+str(index))
                
            if index==33:#lla
                output_char=chars_Siddham["consonants"][27]+chars_Siddham["nukta"]#la+nukta
            else:
                output_char=chars_Siddham["consonants"][index]

        #Vowels
        elif character in chars_Brahmi["vowels"]:
            index=chars_Brahmi["vowels"].index(character)
            if index>8:
                output_char=chars_Siddham["vowels"][index-2]
            elif index>=7 and index<=8:#l or ll
                output_char=chars_Siddham["virama"]+chars_Siddham["vowels_ind"][index+1]
            else:
                output_char=chars_Siddham["vowels"][index]

        #Independent vowels
        elif character in chars_Brahmi["vowels_ind"]:
            index=chars_Brahmi["vowels_ind"].index(character)
            output_char=chars_Siddham["vowels_ind"][index]

        #Anusvara
        elif character==chars_Brahmi["anusvara"]:
            output_char=chars_Siddham["anusvara"]

        # Candrabindu
        elif character==chars_Brahmi["candrabindu"]:
            output_char=chars_Siddham["candrabindu"]

        #Visarga
        elif character==chars_Brahmi["visarga"]:
            output_char=chars_Siddham["visarga"]

        #Virama
        elif character==chars_Brahmi["virama"]:
            output_char=chars_Siddham["virama"]

        #Danda and Other Punctuation
        elif character in chars_Brahmi["danda"]:
            index=chars_Brahmi["danda"].index(character)
            output_char=chars_Siddham["danda"][index]

        #Digits
        elif character in chars_Brahmi["digits"]:
            index=chars_Brahmi["digits"].index(character)
            output_char=str(index)#use western Arabic digits

        #All other cases
        else:
            output_char=character#reuse char

        output=output+output_char

    #Output
    return output

def to_Gr(text):#Converts to Grantha script
    #Declaration
    output=""

    #Processing
    for character in text:
        #Consonants
        if character in chars_Brahmi["consonants"]:
            index=chars_Brahmi["consonants"].index(character)
            output_char=chars_Grantha["consonants"][index]

        #Vowels
        elif character in chars_Brahmi["vowels"]:
            index=chars_Brahmi["vowels"].index(character)
            output_char=chars_Grantha["vowels"][index]

        #Independent Vowels
        elif character in chars_Brahmi["vowels_ind"]:
            index=chars_Brahmi["vowels_ind"].index(character)
            output_char=chars_Grantha["vowels_ind"][index]

        #Anusvara
        elif character==chars_Brahmi["anusvara"]:
            output_char=chars_Grantha["anusvara"][0]

        #Candrabindu
        elif character==chars_Brahmi["candrabindu"]:
            output_char=chars_Grantha["candrabindu"]

        #Visarga
        elif character==chars_Brahmi["visarga"]:
            output_char=chars_Grantha["visarga"]

        #Virama
        elif character==chars_Brahmi["virama"]:
            output_char=chars_Grantha["virama"]

        #Danda
        elif character in chars_Brahmi["danda"]:
            index=chars_Brahmi["danda"].index(character)
            output_char=chars_Devanagari["danda"][index]#Grantha lacks its own danda, uses Devanagari

        #Digits
        elif character in chars_Brahmi["digits"]:
            index=chars_Brahmi["digits"].index(character)
            output_char=chars_Tamil["digits"][index]#Grantha uses Tamil digits

        #Extra
        elif character in chars_Brahmi["extra"]:
            index=chars_Brahmi["extra"].index(character)
            match index:
                case 2:#Old Tamil llla
                    output_char=chars_Grantha["consonants"][32]+chars_Grantha["nukta"]#lla+nukta
                case 3:#Old Tamil rra
                    output_char=chars_Grantha["consonants"][26]+chars_Grantha["nukta"]#ra+nukta
                case 4:#Old Tamil nnna
                    output_char=chars_Grantha["consonants"][19]+chars_Grantha["nukta"]#na+nukta
                case 5:#Bhattiprolu -aa
                    output_char=chars_Grantha["vowels"][0]
                case 6:#Old Tamil virama
                    output_char=chars_Grantha["virama"]
                case 11:#Old Tamil lla
                    output_char=chars_Grantha["consonants"][32]#lla
                case _:
                    output_char=character#reuse char

        #All other chars
        else:
            output_char=character#reuse char

        output=output+output_char

    #Output
    return output