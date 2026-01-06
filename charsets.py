'''
charsets.py
Contains all the character dictionaries for the various Brahmic scripts
'''

#Brahmi
chars_Brahmi={#Dictionary of all Characters in Brahmi Unicode block
    "consonants": (
        '𑀓','𑀔','𑀕','𑀖','𑀗',#Velar
        '𑀘','𑀙','𑀚','𑀛','𑀜',#Palatal
        '𑀝','𑀞','𑀟','𑀠','𑀡',#Retroflex
        '𑀢','𑀣','𑀤','𑀥','𑀦',#Dental
        '𑀧','𑀨','𑀩','𑀪','𑀫',#Labial
        '𑀬','𑀭','𑀮','𑀯','𑀰',#ya, ra, la, va, sha
        '𑀱','𑀲','𑀳','𑀴',#ssa, sa, ha, lla
    ),#Tuple of all consonants
    "vowels": ('𑀸',#aa
               '𑀺','𑀻',#i (U1103A), ii (U1103B)
               '𑀼','𑀽',#u (U1103C), uu (U1103D)
               '𑀾','𑀿',#r (U1103E), rr (U1103F)
               '𑁀','𑁁',#l (U11040), ll (U11041)
               '𑁂','𑁃',#e (U11042), ai (U11043)
               '𑁄','𑁅',#o (U11044), au (U11045)
               ),#Tuple of all dependent vowel signs
    "vowels_ind": ('𑀅','𑀆',#a, aa
                   '𑀇','𑀈',#i, ii
                   '𑀉','𑀊',#u, uu
                   '𑀋','𑀌',#r, rr
                   '𑀍','𑀎',#l, ll
                   '𑀏','𑀐',#e, ai
                   '𑀑','𑀒',#o, au
    ),#Tuple of independent vowels
    "anusvara": '𑀁',
    "candrabindu": '𑀀',
    "visarga": '𑀂',
    "virama": '𑁆',
    "danda": ('𑁇','𑁈'),#Used as period
    "punctuation": ('𑁉','𑁊',#Punctuation dots
                    '𑁋',#Punctuation line
                    '𑁌',#Crescent bar
                    '𑁍',#Lotus
                    ),#Other punctuation
    "digits": ('𑁦','𑁧','𑁨','𑁩','𑁪','𑁫','𑁬','𑁭','𑁮','𑁯'),#Digits 0-9
    "numbers": ('𑁒','𑁓','𑁔','𑁕','𑁖','𑁗','𑁘','𑁙','𑁚','𑁛',#1-10
                '𑁜','𑁝','𑁞','𑁟','𑁠','𑁡','𑁢','𑁣','𑁤','𑁥'#20, 30, 40, 50, 60, 70, 80, 90, 100, 1000
                ),                
    "extra": ('𑀃',#U11003: Jihvamuliya
              '𑀄',#U11004: Upadhmaniya
              '𑀵',#U11035: Old Tamil llla
              '𑀶',#U11036: Old Tamil rra
              '𑀷',#U11037: Old Tamil nnna
              '𑀹',#U11039: Bhattiprolu -aa
              '𑁰',#U11070: Old Tamil Virama
              '𑁱',#U11071: Old Tamil Short e
              '𑁲',#U11072: Old Tamil Short o
              '𑁳',#U11073: Old Tamil Short -e
              '𑁴',#U11074: Old Tamil Short -o
              '𑁵',#U11075: Old Tamil lla
              )#Tuple of all extra chars
}

#Burmese
chars_Burmese={
    "consonants": (
        'က','ခ','ဂ','ဃ','င',#Velar
        'စ','ဆ','ဇ','ဈ','ဉ',#Palatal
        'ဋ','ဌ','ဍ','ဎ','ဏ',#Retroflex
        'တ','ထ','ဒ','ဓ','န',#Dental
        'ပ','ဖ','ဗ','ဘ','မ',#Labial
        'ယ','ရ','လ','ဝ','ၐ',#ya, ra, la, va, sha
        'ၑ','သ','ဟ','ဠ',#ssa, sa, ha, lla
        'ည',#nnya (double nya)
        'ဿ',#great (double sa)
        'ၚ',#Mon nga
        'ၛ',#Mon jha
        'ၜ','ၝ',#Mon bba (ba?), bbe
        'ၡ',#Sgaw Karen sha
        'ၥ',#Western Pwo Karen tha
        'ၦ',#Western Pwo Karen pwa
        'ၰ',#Eastern Pwo Karen Ghwa
        'ၮ',#Eastern Pwo Karen nna
        'ၯ',#Eastern Pwo Karen ywa
        'ၵ','ၶ','ၷ',#Shan ka, kha, ga
        'ၸ','ၺ',#Shan ca, nya
        'ႀ','ၻ','ၼ',#Shan tha, da, na
        'ၽ','ၿ',#Shan pha, ba
        'ႁ',#Shan ha
        'ၾ',#Shan fa
        'ၹ',#Shan za
        'ႎ',#Rumai Palaung fa
        'ျ','ြ','ွ',#medial ya, ra, va
        'ှ',#medial ha
        'ၞ',#Mon medial na
        'ၟ',#Mon medial ma
        'ၠ',#Mon medial la
        'ႂ',#Shan medial wa
    ),
    "vowels": (
        'ာ',#aa
        'ိ','ီ',#i, ii
        'ု','ူ',#u, uu
        'ၖ','ၗ',#r, rr
        'ၘ','ၙ',#l, ll
        'ေ','ဲ',#e, ai
        'ါ',#tall aa
        'ဳ',#Mon ii
        'ဴ',#Mon o
        'ဵ',#e above
        'ၢ',#Sgaw Karen eu
        'ၧ',#Western Pwo Karen eu
        'ၨ',#Western Pwo Karen ue
        'ၱ',#Geba Karen i
        'ၳ',#Kayah u
        'ၴ',#Kayah ee
        'ၲ',#Kayah oe
        'ႃ',#Shan aa
        'ႄ',#Shan ee
        'ႅ',#Shan e above
        'ႆ',#Shan final y
        'ႜ',#Aiton a
        'ႝ',#Aiton ai
    ),
    "vowels_ind": (
        'အ',#a
        'ဣ','ဤ',#i, ii
        'ဥ','ဦ',#u, uu
        'ၒ','ၓ',#r, rr
        'ၔ','ၕ',#l, ll
        'ဧ',#e
        'ဩ','ဪ'#o, au
        'ဢ',#Shan a
        'ဨ',#Mon e
    ),
    "anusvara": 'ံ',
    "visarga": 'း',
    "virama": ('္'
               '်'#Asat (Used at end of word)
               ),
    "danda": ('၊','။'),
    "punctuation": (
        '၌',#locative
        '၍',#completed
        '၎',#aformentioned
        '၏',#genitive
        '႞',#Shan one
        '႟',#Shan exclamation
    ),
    "digits": ('၀','၁','၂','၃','၄','၅','၆','၇','၈','၉',
               '႐','႑','႒','႓','႔','႕','႖','႗','႘','႙',#Shan
               ),#digits 0-9
    "diacritics": (
        '့',#dot below
        'ၣ','ၤ',#tone mark Sgaw Karen hathi, ke pho
        'ၩ','ၪ','ၫ','ၬ','ၭ',#Western Pwo Karen tone 1, 2, 3, 4, 5
        'ႇ','ႈ','ႉ','ႊ',#Shan tone 2, 3, 5, 6
        'ႋ','ႌ',#Shan council tone 2, 3
        'ႍ',#Shan council emphatic tone
        'ႏ',#Rumai Palaung tone 5
        'ႚ','ႛ',#Khamti tone 1, 3
    ),
}#Myanmar Unicode Block
myanmar_extendedA={
    "consonants": (
        'ꩠ',#Khamti ga
        'ꩡ','ꩢ','ꩣ','ꩤ','ꩥ',#Khamti palatals
        'ꩦ','ꩧ','ꩨ','ꩩ',#Khamti tta, ttha, dda, ddha
        'ꩪ','ꩫ',#Khamti da, na
        'ꩳ',#Khamti ra
        'ꩬ','ꩭ','ꩮ',#Khamti sa, ha, lla
        'ꩯ',#Khamti fa
        'ꩱ',#Khamti xa
        'ꩲ',#Khamti za
        'ꩺ',#Aiton ra
        'ꩾ',#Shwe Palaung cha
        'ꩿ',#Shwe Palaung sha
    ),
    "punctuation": (
        '꩷',#Aiton exclamation
        '꩸','꩹',#Aiton one, two
    ),
    "diacritics": (
        'ꩰ',#Khamti reduplication
        'ꩻ',#Pao Karen tone
        'ꩼ','ꩽ',#Tai Laing tone 2, 5
    ),
    "logograms": (
        'ꩴ',#Khamti oay
        'ꩵ',#Khamti qn
        'ꩶ',#Khamti hm
    ),
}#Khamti and Aiton
myanmar_extendedB={
    "consonants": (
        'ꧠ',#Shan gha
        'ꧡ','ꧢ',#Shan cha, jha
        'ꧣ',#Shan nna
        'ꧤ',#Shan bha
        'ꧩ','ꧪ',#Tai Laing ga, gha
        'ꧫ','ꧬ','ꧧ',#Tai Laing ja, jha, nya
        'ꧭ','ꧮ','ꧯ',#Tai Laing dda, ddha, nna
        'ꧻ','ꧼ',#Tai Laing da, dha
        'ꧽ','ꧾ',#Tai Laing ba, bha
        'ꧺ',#Tai Laing lla
        'ꧨ',#Tai Laing fa
    ),
    "punctuation": (
        'ꧦ',#Modifier letter Shan reduplication
    ),
    "digits": ('꧰','꧱','꧲','꧳','꧴','꧵','꧶','꧷','꧸','꧹'),#Tai Laing 0-9
    "diacritics": (
        'ꧥ',#Shan saw
    )
}#Pali and Tai Laing

#Devanagari
chars_Devanagari={#Dictionary of all Devanagari characters
    "consonants": (
        'क','ख','ग','घ','ङ',#Velar
        'च','छ','ज','झ','ञ',#Palatal
        'ट','ठ','ड','ढ','ण',#Retroflex
        'त','थ','द','ध','न',#Dental
        'प','फ','ब','भ','म',#Palatal
        'य','र','ल','व','श',#ya, ra, la, va, sha
        'ष','स','ह','ळ',#ssha, sa, ha, lla
        'ऩ',#nnna
        'ऱ',#rra
        'ऴ',#llla
        'क़','ख़','ग़',#qa, khha, ghha (index 37-39)
        'ज़',#za
        'ड़','ढ़',#dddha, rha (index 41-42)
        'फ़',#fa
        'य़',#yya
        'ॸ',#Marwari dda
        'ॹ',#zha
        'ॺ',#heavy ya
        'ॻ',#gga
        'ॼ',#jja
        'ॾ',#ddda
        'ॿ',#bba
        'ॽ',#glottal stop
    ),#Tuple of all consonants
    "vowels": (
        'ा',#aa
        'ि','ी',#i, ii
        'ु','ू',#u, uu
        'ृ','ॄ',#r, rr
        'ॢ','ॣ',#l, ll
        'े','ै',#e, ai
        'ो','ौ',#o, au
        'ऺ','ऻ'#oe, ooe (used in Kashmiri)
        'ॅ','ॆ',#candra and short e
        'ॉ','ॊ',#candra and short o
        'ॎ',#pristhamatra e
        'ॏ',#aw (short au)
        'ॕ',#candra long e
        'ॖ','ॗ',#ue, uue (used in Kashmiri)
    ),
    "vowels_ind": (
        'अ','आ',#a, aa
        'इ','ई',#i, ii
        'उ','ऊ',#u, uu
        'ऋ','ॠ',#r, rr
        'ऌ','ॡ',#l, ll
        'ए','ऐ',#e, ai
        'ओ','औ',#o, au
        'ॳ','ॴ',#oe, ooe
        'ॲ','ऄ',#candra a, Short a
        'ऍ','ऎ',#candra e, short e
        'ऑ','ऒ',#candra o, short o
        'ॵ',#aw
        'ॶ','ॷ',#ue, uue
    ),#Tuple of independent wovels
    "anusvara": 'ं',
    "candrabindu": ('ँ','ऀ'),
    "visarga": 'ः',
    "virama": '्',
    "nukta": '़',
    "danda": ('।','॥'),
    "punctuation": (
        'ऽ',#Avagraha
        '॰',#laghava (abbreviation sign)
        'ॱ',#high spacing dot
    ),
    "digits": ('०','१','२','३','४','५','६','७','८','९'),#digits 0-9
    "stress": (
        '॑',#udatta
        '॒ ',#anudatta
    ),#stress signs
    "accents": (
        '॓',#grave accent
        '॔',#acute accent
    ),
    "extra": (
        'ॐ',#om
    )
}
chars_Devanagari_Extended=('꣠','꣡','꣢','꣣','꣤','꣥','꣦','꣧','꣨','꣩',#Combining digits (index 0-9)
                            '꣪','꣫','꣬','꣭','꣮','꣯','꣰',#Combining letters (index 10-16)
                            '꣱',#Combining avagraha
                            'ꣲ','ꣳ','ꣴ','ꣵ','ꣶ','ꣷ',#candrabindu (index 18-23)
                            '꣸',
                            '꣹',#Gap filler
                            'ꣻ',#headstroke
                            '꣼',#Siddham (index 27)
                            'ꣽ',#Jain OM
                            'ꣾ','ꣿ'#independent ay, ay
                            )

#Grantha
chars_Grantha={
    "consonants": (
        '𑌕','𑌖','𑌗','𑌘','𑌙',#velar
        '𑌚','𑌛','𑌜','𑌝','𑌞',#palatal
        '𑌟','𑌠','𑌡','𑌢','𑌣',#retroflex
        '𑌤','𑌥','𑌦','𑌧','𑌨',#dental
        '𑌪','𑌫','𑌬','𑌭','𑌮',#labial
        '𑌯','𑌰','𑌲','𑌵','𑌶',#ya, ra, la, va, sha
        '𑌷','𑌸','𑌹','𑌳',#ssa, sa, ha, lla
    ),
    "vowels": (
        '𑌾',#aa
        '𑌿','𑍀',#i, ii
        '𑍁','𑍂',#u, uu
        '𑍃','𑍄',#r, rr
        '𑍢','𑍣',#l, ll
        '𑍇','𑍈',#e, ai
        '𑍋','𑍌',#o, au
        '𑍗',#au length mark
    ),
    "vowels_ind": (
        '𑌅','𑌆',#a, aa
        '𑌇','𑌈',#i, ii
        '𑌉','𑌊',#u, uu
        '𑌋','𑍠',#r, rr
        '𑌌','𑍡',#l, ll
        '𑌏','𑌐',#e, ai
        '𑌓','𑌔',#o, au
    ),
    "anusvara": ('𑌂',
                 '𑌀'#Combining anusvara above
                 ),
    "candrabindu": '𑌁',
    "visarga": '𑌃',
    "virama": '𑍍',
    "nukta": '𑌼',
    "punctuation": (
        '𑌽',#avagraha
        '𑍐',#om
        '𑍝',#pluta
        '𑍞','𑍟',#vedic anusvara, vedic double anusvara
        ),
    "diacritics": ('𑌻',#combining bindu below
                   '𑍦','𑍧','𑍨','𑍩','𑍪','𑍫','𑍬',#combining digits 0-6
                   '𑍰',#combining a
                   '𑍱',#combining ka
                   '𑍲',#combining na
                   '𑍳',#combining vi
                   '𑍴',#combining pa
                   ),
}#Dictionary of all chars in Grantha unicode block

#Khmer
chars_Khmer={#Khmer Unicode Block
    "consonants": (
        'ក','ខ','គ','ឃ','ង',#Velar
        'ច','ឆ','ជ','ឈ','ញ',#Palatal
        'ដ','ឋ','ឌ','ឍ','ណ',#Retroflex
        'ត','ថ','ទ','ធ','ន',#Dental
        'ប','ផ','ព','ភ','ម',#Labial
        'យ','រ','ល','វ','ឝ',#ya, ra, la, va, sha
        'ឞ','ស','ហ','ឡ',#ssa, sa, ha, lla
    ),
    "vowels": (
        'ា',#aa
        'ិ','ី',#i, ii
        'ុ','ូ',#u, uu
        'េ','ៃ',#e, ai
        'ោ','ៅ',#o, au
        'ឹ','ឺ',#y, yy
        'ើ','ឿ','ៀ',
        'ែ',#ae (index 14)
        'ួ',
    ),
    "vowels_ind": (
        'អ','ឤ',#a, aa (deprecated)
        'ឥ','ឦ',#i, ii
        'ឧ','ឩ',#u, uu
        'ឫ','ឬ',#r, rr
        'ឭ','ឮ',#l, ll
        'ឯ','ឰ',#e, ai
        'ឱ','ឳ',#o, au
        'ឲ',#Alternate o (index 14)
        'ឣ',#Deprecated a (index 15)
        'ឨ','ឪ',
    ),
    "anusvara": 'ំ',
    "visarga": 'ះ',
    "virama": ('្','៑',
                '៝',#obsolete virama
                ),
    "danda": ('។','៕'),
    "punctuation": (
        '៖',#colon
        'ៗ',#reduplication sign
        '៘',
        '៙',#Chicken eye
        '៚',#cow urine
        '៛',#Riel
        'ៜ',#Avagraha
    ),
    "digits": ('០','១','២','៣','៤','៥','៦','៧','៨','៩'),#0-9
    "diacritics": (
        'ៈ',
        '៉','៊',#Consonant shifters
        '់',
        '៌',#repha
        '៍',#killer diacritic
        '៎','៏','័'
        '៓',#Lunar date symbol
    ),
    "numeric_symbols": ('៰','៱','៲','៳','៴','៵','៶','៷','៸','៹'),#used for divination
    "lunar_symbols": ('᧠','᧡','᧢','᧣','᧤','᧥','᧦','᧧','᧨','᧩','᧪','᧫','᧬','᧭','᧮','᧯',
                        '᧰','᧱','᧲','᧳','᧴','᧵','᧶','᧷','᧸','᧹','᧺','᧻','᧼','᧽','᧾','᧿')#Khmer symbols block
}

#Roman
digits_Latin=('0','1','2','3','4','5','6','7','8','9')#Siddham and Sinhala use Latin digits

#Siddham
chars_Siddham={#Siddham Unicode block
    "consonants": (
        '𑖎','𑖏','𑖐','𑖑','𑖒',#Velar
        '𑖓','𑖔','𑖕','𑖖','𑖗',#Palatal
        '𑖘','𑖙','𑖚','𑖛','𑖜',#Retroflex
        '𑖝','𑖞','𑖟','𑖠','𑖡',#Dental
        '𑖢','𑖣','𑖤','𑖥','𑖦',#Labial
        '𑖧','𑖨','𑖩','𑖪','𑖫',#ya, ra, la, va, sha
        '𑖬','𑖭','𑖮',#ssha, sa, ha
    ),
    "vowels": (
        '𑖯',#aa
        '𑖰','𑖱',#i, ii
        '𑖲','𑖳',#u, uu
        '𑖴','𑖵',#r, rr
        '𑖸','𑖹',#e, ai
        '𑖺','𑖻',#o, au
        '𑗜',#alternate u
        '𑗝',#alternate uu
    ),
    "vowels_ind": (
        '𑖀','𑖁',#a, aa
        '𑖂','𑖃',#i, ii
        '𑖄','𑖅',#u, uu
        '𑖆','𑖇',#r, rr
        '𑖈','𑖉',#l, ll
        '𑖊','𑖋',#e, ai
        '𑖌','𑖍',#o, au
        '𑗘','𑗙',#alternate i
        '𑗚',#alternate ii
        '𑗛',#alternate u
    ),
    "anusvara": '𑖽',
    "candrabindu": '𑖼',
    "visarga": '𑖾',
    "virama": '𑖿',
    "nukta": '𑗀',
    "danda": ('𑗂','𑗃'),
    "punctuation": (
        '𑗁',#siddham
        '𑗄','𑗅',#separator dot/bar
        '𑗆','𑗇','𑗈',#Repitition marks
        '𑗉',#end of text
        '𑗊','𑗋','𑗌','𑗍','𑗎','𑗏','𑗐','𑗑','𑗒','𑗓','𑗔','𑗕','𑗖','𑗗',#section marks
    )
}

#Sinhala
chars_Sinhala={
    "consonants": (
        'ක','ඛ','ග','ඝ','ඞ',#velar
        'ච','ඡ','ජ','ඣ','ඤ',#palatal
        'ට','ඨ','ඩ','ඪ','ණ',#retroflex
        'ත','ථ','ද','ධ','න',#dental
        'ප','ඵ','බ','භ','ම',#labial
        'ය','ර','ල','ව','ශ',#ya, ra, la, va, sha
        'ෂ','ස','හ','ළ',#ssha, sa, ha, lla
        'ඟ',#nga 2?
        'ඥ','ඦ',#jna, nja
        'ඬ',#ndda
        'ඳ',#nda
        'ඹ',#mba
        'ෆ',#fa
    ),
    "vowels": (
        'ා',#aa
        'ි','ී',#i, ii
        'ු','ූ',#u, uu
        'ෘ','ෲ',#r, rr
        'ෟ','ෳ',#l, ll
        'ෙ','ෛ',#e, ai
        'ො','ෞ',#o, au
        'ේ',#long e
        'ෝ',#long o
        'ැ','ෑ',#ae, #aee
    ),
    "vowels_ind": (
        'අ','ආ',#a, aa
        'ඉ','ඊ',#i, ii
        'උ','ඌ',#u, uu
        'ඍ','ඎ',#r, rr
        'ඏ','ඐ',#l, ll
        'එ','ඓ',#e, ai
        'ඔ','ඖ',#o, au
        'ඒ',#long e
        'ඕ',#long o
        'ඇ','ඈ',#ae, aee
    ),
    "anusvara": 'ං',
    "candrabindu": 'ඁ',
    "visarga": 'ඃ',
    "virama": '්',
    "danda": '෴',#not commonly used today
    "digits": ('෦','෧','෨','෩','෪','෫','෬','෭','෮','෯'),#0-9 (not commonly used today)
}#Sinhala Unicode block
sinhala_archaic_numbers=('𑇡','𑇢','𑇣','𑇤','𑇥','𑇦','𑇧','𑇨','𑇩',#1-9
                         '𑇪','𑇫','𑇬','𑇭','𑇮','𑇯','𑇰','𑇱','𑇲',#10, 20, 30, 40, 50, 60, 70, 80, 90
                         '𑇳','𑇴',#100, 1000
                         )

#Tamil
chars_Tamil={
    "consonants": (
        'க','ங',#ka, nga
        'ச','ஜ','ஞ',#ca, ja, nya
        'ட','ண',#tta, nna
        'த','ந',#ta, na
        'ப','ம',#pa, ma
        'ய','ர','ல','வ','ஶ',#ya, ra, la, va, sha
        'ஷ','ஸ','ஹ','ள',#ssa, sa, ha, lla
        'ன',#nnna
        'ற',#rra
        'ழ',#llla
    ),
    "vowels": (
        'ா',#aa
        'ி','ீ',#i, ii
        'ு','ூ',#u, uu
        'ெ','ை',#e, ai
        'ொ','ௌ',#o, au
        'ே',#ee
        'ோ',#oo
        'ௗ',#au length mark
    ),
    "vowels_ind": (
        'அ','ஆ',#a, aa
        'இ','ஈ',#i, ii
        'உ','ஊ',#u, uu
        'எ','ஐ',#e, ai
        'ஒ','ஔ',#o, au
        'ஏ',#ee
        'ஓ',#oo
    ),
    "anusvara": 'ஂ',
    "visarga": 'ஃ',
    "virama": '்',
    "digits": ('௦','௧','௨','௩','௪','௫','௬','௭','௮','௯'),#0-9
    "numbers": ('௰','௱','௲'),#10, 100, 1000
    "extra": (
        'ௐ',#om
        '௳','௴','௵',#day, month, year
        '௶','௷',#debit, credit
        '௸',#as above
        '௹'#rupee
        '௺',#num
        )
}#All chars in Tamil unicode block

#Thai
chars_Thai={
    "consonants": (
        'ก','ข','ค','ฆ','ง',#Velar
        'จ','ฉ','ช','ฌ','ญ',#Palatal
        'ฏ','ฐ','ฑ','ฒ','ณ',#Retroflex
        'ต','ถ','ท','ธ','น',#Dental
        'ป','ผ','พ','ภ','ม',#Labial
        'ย','ร','ล','ว','ศ',#ya, ra, la, va, sha
        'ษ','ส','ห','ฬ',#ssha, sa, ha, lla
        'ฃ','ฅ',#kha 2, ga 2 (both obsolete)
        'ซ',#ja 2?
        'ฎ',#tta 1?
        'ด',#ta 1?
        'บ',#pa 1?
        'ฝ',#fa
        'ฟ',#pha 2
        'ฮ',#ha 2
    ),
    "vowels": (#left vowels use VISUAL ORDER
        'า',#aa
        'ิ','ี',#i, ii
        'ุ','ู',#u, uu
        'เ','ไ',#e, ai
        'โ',#o
        'ึ','ื',#y, yy
        'ั',#aa 2?
        'ำ',#am (index 11)
        'แ',#ae
        'ใ',#ai 1 (index 13)
        'ๅ',#r length mark (index 14)
    ),
    "vowels_ind": (
        'อ',#a
        'ฤ',#r
        'ฦ',#l
    ),
    "anusvara": 'ํ',
    "visarga": 'ะ',
    "virama": ('ฺ',
                '๎'#yamakkan (obsolete)
                ),
    "danda": ('ฯ','๚'),
    "punctuation": (
        '฿',#Baht sign
        'ๆ',#reduplication sign
        '๏',#chicken eye
        '๛',#cow urine
    ),
    "digits": ('๐','๑','๒','๓','๔','๕','๖','๗','๘','๙'),
    "diacritics": (
        '็',#shortens vowel
        '่',#tone mark 1 (Khmer ់?)
        '้',#tone mark 2
        '๊',#tone mark 3
        '๋',#tone mark 4 (Khmer ៎?)
        '์',#killer diacritic (Khm ៍)
    )
}