'''
thai.py
handles conversion with Thai script as input
Thai script used from 1283 to the present in Thailand to write Thai language. Evolved from Khmer script.
Works, success!
'''

from charsets import chars_Thai, chars_Khmer

#functions
def is_top_vowel(vowel):#Determines if a vowel is a top vowel
    if vowel==chars_Thai["vowels"][1] or vowel==chars_Thai["vowels"][2]:#i or ii
        return True
    elif vowel==chars_Thai["anusvara"]:
        return True
    else:
        return False
    
def is_Th_digraph(pre_cluster,c1,c2):#determines if the consonant cluster is a digraph
    if (pre_cluster not in chars_Thai["consonants"] 
        and pre_cluster not in chars_Thai["vowels"]
        and pre_cluster not in chars_Thai["vowels_ind"]
        and pre_cluster not in chars_Thai["anusvara"]
        and pre_cluster not in chars_Thai["visarga"]
        and pre_cluster not in chars_Thai["virama"]
        and pre_cluster not in chars_Thai["diacritics"]):#word-initial cluster (following Aksharamuka?)
        return True
    elif (c2==chars_Thai["consonants"][25]
          or c2==chars_Thai["consonants"][26]
          or c2==chars_Thai["consonants"][27]
          or c2==chars_Thai["consonants"][28]):#2nd consonant is semivowel (ya, ra, la, va)
        return True
    elif c1==chars_Thai["consonants"][32] or c2==chars_Thai["consonants"][32]:#1st or 2nd consonant is ha (following Aksharamukha?)
        return True
    elif c1==chars_Thai["consonants"][31]:#1st consonant is sa (following Aksharamukha?)
        return True
    else:
        return False
    
def to_Kh(text):#Convert to Khmer script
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
        if character in chars_Thai["consonants"]:
            index=chars_Thai["consonants"].index(character)
            #Repha handling
            if index==26 and char_next==chars_Thai["virama"][0]:#Repha with virama after
                if is_top_vowel(char_next3):
                    output_char=chars_Khmer["consonants"][26]#normal ra
                elif char_next2==chars_Thai["consonants"][25] or char_next2==chars_Thai["consonants"][31]:#ya or sa
                    output_char=chars_Khmer["consonants"][26]#normal ra
                elif char_next3==chars_Thai["virama"][0]:
                    if char_next4 in chars_Thai["consonants"]:#If it's a consonant
                        if is_top_vowel(char_next5):
                            output_char=chars_Khmer["consonants"][26]#normal ra
                        elif char_next5 in chars_Thai["vowels"] and is_top_vowel(char_next6):
                            output_char=chars_Khmer["consonants"][26]#normal ra
                        else:
                            output_char=convert_repha_Kh(chars_Thai["consonants"],char_next2)#Repha
                            skip_count=2#Increment index
                    else:
                        output_char=chars_Khmer["consonants"][26]#normal ra
                elif char_next3 in chars_Thai["vowels"] and is_top_vowel(char_next4):
                    output_char=chars_Khmer["consonants"][26]#normal ra
                else:
                    output_char=convert_repha_Kh(chars_Thai["consonants"],char_next2)#Repha
                    skip_count=2#Increment index
            elif index>=34 and index<=35:#kha 2 and ga 2
                output_char=chars_Khmer["consonants"][index-33]
            elif index==36:#ja 2
                output_char=chars_Khmer["consonants"][7]
            elif index==37:#tta 1
                output_char=chars_Khmer["consonants"][10]
            elif index==38:#ta 1
                output_char=chars_Khmer["consonants"][15]
            elif index==39:#pa 1
                output_char=chars_Khmer["consonants"][20]
            elif index==40:#fa
                output_char=character#reprint char
            elif index==41:#pha 2
                output_char=chars_Khmer["consonants"][21]
            elif index==42:#ha 2
                output_char=chars_Khmer["consonants"][32]
            else:
                output_char=chars_Khmer["consonants"][index]

        #Vowels
        elif character in chars_Thai["vowels"]:
            index=chars_Thai["vowels"].index(character)
            if index>=1 and index<=4:#i, ii, u, uu
                if char_prev_Kh==chars_Khmer["vowels_ind"][0]:#a
                    output=output[:-1]#Pop
                    output_char=chars_Khmer["vowels_ind"][index+1]#print corresponding independent vowel
                else:
                    output_char=chars_Khmer["vowels"][index]
            elif index==5:#e (front vowel)
                if char_next2 in chars_Thai["virama"]:#indicates consonant cluster
                    cluster=char_next+char_next2+char_next3
                    cluster_Kh=to_Kh(cluster)#recursively process consonant cluster 1st
                    if char_next4==chars_Thai["vowels"][0]:#aa
                        output_char=cluster_Kh+chars_Khmer["vowels"][8]#au
                        skip_count+=4
                    elif char_next4==chars_Thai["vowels"][11]:#am
                        output_char=cluster_Kh+chars_Khmer["vowels"][8]+chars_Khmer["anusvara"]#au+anusvara
                        skip_count+=4
                    else:
                        output_char=cluster_Kh+chars_Khmer["vowels"][index]#e
                        skip_count+=3
                else:#no consonant cluster
                    if char_next2==chars_Thai["vowels"][0]:#aa
                        if char_next==chars_Thai["vowels_ind"][0]:#independent a
                            output_char=chars_Khmer["vowels_ind"][13]
                        else:
                            output_char=to_Kh(char_next)+chars_Khmer["vowels"][8]#au
                        skip_count+=2
                    elif char_next2==chars_Thai["vowels"][11]:#am
                        output_char=to_Kh(char_next)+chars_Khmer["vowels"][8]+chars_Khmer["anusvara"]#au+anusvara
                        skip_count+=2
                    else:
                        if char_next==chars_Thai["vowels_ind"][0]:#independent a
                            output_char=chars_Khmer["vowels_ind"][10]#independent e
                        else:
                            output_char=to_Kh(char_next)+chars_Khmer["vowels"][index]#e
                        skip_count+=1
            elif index>=6 and index<=7:#ai, o (front vowels)
                if char_next2 in chars_Thai["virama"]:#indicates consonant cluster
                    cluster=char_next+char_next2+char_next3
                    cluster_Kh=to_Kh(cluster)#recursively process consonant cluster 1st
                    output_char=cluster_Kh+chars_Khmer["vowels"][index]
                    skip_count+=3
                else:#no consonant cluster
                    if char_next==chars_Thai["vowels_ind"][0]:#independent a
                        output_char=chars_Khmer["vowels_ind"][index+5]
                    else:
                        output_char=to_Kh(char_next)+chars_Khmer["vowels"][index]
                    skip_count+=1
            elif index>=8 and index<=9:#y, yy
                output_char=chars_Khmer["vowels"][index+1]
            elif index==10:#aa 2
                output_char=chars_Khmer["vowels"][0]
            elif index==11:#am
                output_char=chars_Khmer["vowels"][0]+chars_Khmer["anusvara"]#aa+anusvara
            elif index==12:#ae
                output_char=chars_Khmer["vowels"][14]
            elif index==13:#ai 1?
                if char_next2 in chars_Thai["virama"]:#indicates consonant cluster
                    cluster=char_next+char_next2+char_next3
                    cluster_Kh=to_Kh(cluster)#recursively process consonant cluster 1st
                    output_char=cluster_Kh+chars_Khmer["vowels"][6]
                    skip_count+=3
                else:#no consonant cluster
                    if char_next==chars_Thai["vowels_ind"][0]:#independent a
                        output_char=chars_Khmer["vowels_ind"][11]#independent ai
                    else:
                        output_char=to_Kh(char_next)+chars_Khmer["vowels"][6]
                    skip_count+=1
            elif index==14:#r length mark
                if char_prev_Kh==chars_Khmer["vowels_ind"][6]:#r
                    output=output[:-1]#pop
                    output_char=chars_Khmer["vowels_ind"][7]#rr
                elif char_prev_Kh==chars_Khmer["vowels_ind"][8]:#l
                    output=output[:-1]#pop
                    output_char=chars_Khmer["vowels_ind"][9]#ll
                else:#This should not occur
                    output_char=character#reprint char
                    print(f"Error, invalid character found: {character}")
            else:
                output_char=chars_Khmer["vowels"][index]
                
        #Independent Vowels
        elif character in chars_Thai["vowels_ind"]:
            index=chars_Thai["vowels_ind"].index(character)
            if index==1:#r
                output_char=chars_Khmer["vowels_ind"][6]
            elif index==2:#l
                output_char=chars_Khmer["vowels_ind"][8]
            else:
                output_char=chars_Khmer["vowels_ind"][index]

        #Anusvara
        elif character==chars_Thai["anusvara"]:
            output_char=chars_Khmer["anusvara"]

        #Visarga
        elif character==chars_Thai["visarga"]:
            output_char=chars_Khmer["visarga"]

        #Virama
        elif character in chars_Thai["virama"]:
            if char_next in chars_Thai["consonants"] or char_next in chars_Thai["vowels"]:
                output_char=chars_Khmer["virama"][0]
            elif char_next in chars_Thai["vowels_ind"] and char_next!=chars_Thai["vowels_ind"][0]:#Indepent vowels r and l (not a):
                output_char=chars_Khmer["virama"][0]
            else:#end of word
                output_char=chars_Khmer["virama"][1]

        #Danda
        elif character in chars_Thai["danda"]:
            index=chars_Thai["danda"].index(character)
            output_char=chars_Khmer["danda"][index]

        #Punctuation
        elif character in chars_Thai["punctuation"]:
            index=chars_Thai["punctuation"].index(character)
            if index==1:#reduplication sign
                output_char=chars_Khmer["punctuation"][index]
            elif index>=2 and index<=3:#chicken eye, cow urine
                output_char=chars_Khmer["punctuation"][index+1]
            else:
                output_char=character#reprint char

        #Digits
        elif character in chars_Thai["digits"]:
            index=chars_Thai["digits"].index(character)
            output_char=chars_Khmer["digits"][index]

        #Diacritics
        elif character in chars_Thai["diacritics"]:
            index=chars_Thai["diacritics"].index(character)
            if index==1:
                output_char=chars_Khmer["diacritics"][3]
            elif index==4:
                output_char=chars_Khmer["diacritics"][6]
            elif index==5:
                output_char=chars_Khmer["diacritics"][5]
            else:
                output_char=character

        #Other characters
        else:
            output_char=character

        output=output+output_char
        char_prev_Kh=output_char#update previous Khmer char

    #Output
    return output