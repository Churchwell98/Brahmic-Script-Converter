'''
Docstring for roman
Handles conversion with Roman script as input
Based on International Alphabet of Sanskrit Transliteration (IAST)
'''

from charsets import chars_Brahmi

#Functions
def to_Br(text):
    def vowel_check(vowel,vowel2):#Determines what Brahmi vowel should be placed after a consonant
        vowel_Br=''
        num_skip=1#Number of vowels to skip
        match vowel:
            case 'a'|'A':
                if vowel2=='i' or vowel2=='I':#dipthong ai
                    vowel_Br=chars_Brahmi["vowels"][10]
                    num_skip=2
                elif vowel2=='u' or vowel2=='U':#dipthong au
                    vowel_Br=chars_Brahmi["vowels"][12]
                    num_skip=2
                else:
                    pass#No vowel
            case 'ā'|'Ā':
                vowel_Br=chars_Brahmi["vowels"][0]
            case 'i'|'I':
                vowel_Br=chars_Brahmi["vowels"][1]
            case 'ī'|'Ī':
                vowel_Br=chars_Brahmi["vowels"][2]
            case 'u'|'U':
                vowel_Br=chars_Brahmi["vowels"][3]
            case 'ū'|'Ū':
                vowel_Br=chars_Brahmi["vowels"][4]
            case 'ṛ'|'Ṛ':
                vowel_Br=chars_Brahmi["vowels"][5]
            case 'ṝ'|'Ṝ':
                vowel_Br=chars_Brahmi["vowels"][6]
            case 'ḷ'|'Ḷ':
                vowel_Br=chars_Brahmi["vowels"][7]
            case 'ḹ'|'Ḹ':
                vowel_Br=chars_Brahmi["vowels"][8]
            case 'e'|'E':
                vowel_Br=chars_Brahmi["vowels"][9]
            case 'o'|'O':
                vowel_Br=chars_Brahmi["vowels"][11]
            case _:#not a vowel
                vowel_Br=chars_Brahmi["virama"]#Put a virama instead
                num_skip=0#Don't skip anything

        return (vowel_Br,num_skip)
        
    #Declaration
    output=""
    skip_count=0
    combining_candrabindu='\u0310'
    combining_macron_below='\u0331'
    combining_breve_below='\u032e'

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
        if i<len(text)-2:
            char_next2=text[i+2]
        else:
            char_next2=''
        if i<len(text)-3:
            char_next3=text[i+3]
        else:
            char_next3=''

        match character:
            #Consonants
            case 'k'|'K':
                if char_next=='h' or char_next=='H':#aspirated
                    output_char=chars_Brahmi["consonants"][1]+vowel_check(char_next2,char_next3)[0]
                    skip_count=1+vowel_check(char_next2,char_next3)[1]#Skip aspirate consonant + vowel check
                else:
                    output_char=chars_Brahmi["consonants"][0]+vowel_check(char_next,char_next2)[0]
                    skip_count+=vowel_check(char_next,char_next2)[1]
            case 'g'|'G':
                if char_next=='h' or char_next=='H':#aspirated
                    output_char=chars_Brahmi["consonants"][3]+vowel_check(char_next2,char_next3)[0]
                    skip_count=1+vowel_check(char_next2,char_next3)[1]#Skip aspirate consonant + vowel check
                else:
                    output_char=chars_Brahmi["consonants"][2]+vowel_check(char_next,char_next2)[0]
                    skip_count+=vowel_check(char_next,char_next2)[1]
            case 'ṅ'|'Ṅ':
                output_char=chars_Brahmi["consonants"][4]+vowel_check(char_next,char_next2)[0]
                skip_count+=vowel_check(char_next,char_next2)[1]
            case 'c'|'C':
                if char_next=='h' or char_next=='H':#aspirated
                    output_char=chars_Brahmi["consonants"][6]+vowel_check(char_next2,char_next3)[0]
                    skip_count=1+vowel_check(char_next2,char_next3)[1]#Skip aspirate consonant + vowel check
                else:
                    output_char=chars_Brahmi["consonants"][5]+vowel_check(char_next,char_next2)[0]
                    skip_count+=vowel_check(char_next,char_next2)[1]
            case 'j'|'J':
                if char_next=='h' or char_next=='H':#aspirated
                    output_char=chars_Brahmi["consonants"][8]+vowel_check(char_next2,char_next3)[0]
                    skip_count=1+vowel_check(char_next2,char_next3)[1]#Skip aspirate consonant + vowel check
                else:
                    output_char=chars_Brahmi["consonants"][7]+vowel_check(char_next,char_next2)[0]
                    skip_count+=vowel_check(char_next,char_next2)[1]
            case 'ñ'|'Ñ':
                output_char=chars_Brahmi["consonants"][9]+vowel_check(char_next,char_next2)[0]
                skip_count+=vowel_check(char_next,char_next2)[1]
            case 'ṭ'|'Ṭ':
                if char_next=='h' or char_next=='H':#aspirated
                    output_char=chars_Brahmi["consonants"][11]+vowel_check(char_next2,char_next3)[0]
                    skip_count=1+vowel_check(char_next2,char_next3)[1]#Skip aspirate consonant + vowel check
                else:
                    output_char=chars_Brahmi["consonants"][10]+vowel_check(char_next,char_next2)[0]
                    skip_count+=vowel_check(char_next,char_next2)[1]
            case 'ḍ'|'Ḍ':
                if char_next=='h' or char_next=='H':#aspirated
                    output_char=chars_Brahmi["consonants"][13]+vowel_check(char_next2,char_next3)[0]
                    skip_count=1+vowel_check(char_next2,char_next3)[1]#Skip aspirate consonant + vowel check
                else:
                    output_char=chars_Brahmi["consonants"][12]+vowel_check(char_next,char_next2)[0]
                    skip_count+=vowel_check(char_next,char_next2)[1]
            case 'ṇ'|'Ṇ':
                output_char=chars_Brahmi["consonants"][14]+vowel_check(char_next,char_next2)[0]
                skip_count+=vowel_check(char_next,char_next2)[1]
            case 't'|'T':
                if char_next=='h' or char_next=='H':#aspirated
                    output_char=chars_Brahmi["consonants"][16]+vowel_check(char_next2,char_next3)[0]
                    skip_count=1+vowel_check(char_next2,char_next3)[1]#Skip aspirate consonant + vowel check
                else:
                    output_char=chars_Brahmi["consonants"][15]+vowel_check(char_next,char_next2)[0]
                    skip_count+=vowel_check(char_next,char_next2)[1]
            case 'd'|'D':
                if char_next=='h' or char_next=='H':#aspirated
                    output_char=chars_Brahmi["consonants"][18]+vowel_check(char_next2,char_next3)[0]
                    skip_count=1+vowel_check(char_next2,char_next3)[1]#Skip aspirate consonant + vowel check
                else:
                    output_char=chars_Brahmi["consonants"][17]+vowel_check(char_next,char_next2)[0]
                    skip_count+=vowel_check(char_next,char_next2)[1]
            case 'n'|'N':
                output_char=chars_Brahmi["consonants"][19]+vowel_check(char_next,char_next2)[0]
                skip_count+=vowel_check(char_next,char_next2)[1]
            case 'p'|'P':
                if char_next=='h' or char_next=='H':#aspirated
                    output_char=chars_Brahmi["consonants"][21]+vowel_check(char_next2,char_next3)[0]
                    skip_count=1+vowel_check(char_next2,char_next3)[1]#Skip aspirate consonant + vowel check
                else:
                    output_char=chars_Brahmi["consonants"][20]+vowel_check(char_next,char_next2)[0]
                    skip_count+=vowel_check(char_next,char_next2)[1]
            case 'b'|'B':
                if char_next=='h' or char_next=='H':#aspirated
                    output_char=chars_Brahmi["consonants"][23]+vowel_check(char_next2,char_next3)[0]
                    skip_count=1+vowel_check(char_next2,char_next3)[1]#Skip aspirate consonant + vowel check
                else:
                    output_char=chars_Brahmi["consonants"][22]+vowel_check(char_next,char_next2)[0]
                    skip_count+=vowel_check(char_next,char_next2)[1]
            case 'm'|'M':
                if char_next==combining_candrabindu:#candrabindu
                    output_char=chars_Brahmi["candrabindu"]
                    skip_count+=1
                else:
                    output_char=chars_Brahmi["consonants"][24]+vowel_check(char_next,char_next2)[0]
                    skip_count+=vowel_check(char_next,char_next2)[1]
            case 'y'|'Y':
                output_char=chars_Brahmi["consonants"][25]+vowel_check(char_next,char_next2)[0]
                skip_count+=vowel_check(char_next,char_next2)[1]
            case 'r'|'R':
                output_char=chars_Brahmi["consonants"][26]+vowel_check(char_next,char_next2)[0]
                skip_count+=vowel_check(char_next,char_next2)[1]
            case 'l'|'L':
                output_char=chars_Brahmi["consonants"][27]+vowel_check(char_next,char_next2)[0]
                skip_count+=vowel_check(char_next,char_next2)[1]
            case 'v'|'V':
                output_char=chars_Brahmi["consonants"][28]+vowel_check(char_next,char_next2)[0]
                skip_count+=vowel_check(char_next,char_next2)[1]
            case 'ś'|'Ś':
                output_char=chars_Brahmi["consonants"][29]+vowel_check(char_next,char_next2)[0]
                skip_count+=vowel_check(char_next,char_next2)[1]
            case 'ṣ'|'Ṣ':
                output_char=chars_Brahmi["consonants"][30]+vowel_check(char_next,char_next2)[0]
                skip_count+=vowel_check(char_next,char_next2)[1]
            case 's'|'S':
                output_char=chars_Brahmi["consonants"][31]+vowel_check(char_next,char_next2)[0]
                skip_count+=vowel_check(char_next,char_next2)[1]
            case 'h'|'H':
                if char_next==combining_macron_below:#Jihvamuliya
                    output_char=chars_Brahmi["extra"][0]
                    skip_count+=1
                elif char_next==combining_breve_below:#Upadhmaniya
                    output_char=chars_Brahmi["extra"][1]
                    skip_count+=1
                else:
                    output_char=chars_Brahmi["consonants"][32]+vowel_check(char_next,char_next2)[0]
                    skip_count+=vowel_check(char_next,char_next2)[1]
            case 'ḻ'|'Ḻ'|'l̤'|'L̤':
                output_char=chars_Brahmi["consonants"][33]+vowel_check(char_next,char_next2)[0]
                skip_count+=vowel_check(char_next,char_next2)[1]

            #Vowels
            case 'a'|'A':
                if char_next=='i' or char_next=='I':
                    output_char=chars_Brahmi["vowels_ind"][11]
                    skip_count+=1
                elif char_next=='u' or char_next=='U':
                    output_char=chars_Brahmi["vowels_ind"][13]
                    skip_count+=1
                else:
                    output_char=chars_Brahmi["vowels_ind"][0]
            case 'ā'|'Ā':
                output_char=chars_Brahmi["vowels_ind"][1]
            case 'i'|'I':
                output_char=chars_Brahmi["vowels_ind"][2]
            case 'ī'|'Ī':
                output_char=chars_Brahmi["vowels_ind"][3]
            case 'u'|'U'|'ü'|'Ü':
                output_char=chars_Brahmi["vowels_ind"][4]
            case 'ū'|'Ū':
                output_char=chars_Brahmi["vowels_ind"][5]
            case 'ṛ'|'Ṛ':
                output_char=chars_Brahmi["vowels_ind"][6]
            case 'ṝ'|'Ṝ':
                output_char=chars_Brahmi["vowels_ind"][7]
            case 'ḷ'|'Ḷ':
                output_char=chars_Brahmi["vowels_ind"][8]
            case 'ḹ'|'Ḹ':
                output_char=chars_Brahmi["vowels_ind"][9]
            case 'e'|'E':
                output_char=chars_Brahmi["vowels_ind"][10]
            case 'o'|'O':
                output_char=chars_Brahmi["vowel_ind"][12]
    
            #Anusvara
            case 'ṃ'|'Ṃ'|'ṁ'|'Ṁ':
                output_char=chars_Brahmi["anusvara"]

            #Visarga
            case 'ḥ'|'Ḥ':
                output_char=chars_Brahmi["visarga"]

            #Danda
            case '.':
                if char_next=='.':
                    output_char=chars_Brahmi["danda"][1]#double danda
                    skip_count+=1
                else:
                    output_char=chars_Brahmi["danda"][0]

            #Digits
            case '0'|'1'|'2'|'3'|'4'|'5'|'6'|'7'|'8'|'9':
                index=int(character)
                output_char=chars_Brahmi["digits"][index]

            #All other characters
            case _:
                output_char=character

        output=output+output_char

    #Output
    return output