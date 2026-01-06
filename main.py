'''
Brahmic Script Converter 2
Creator: Dylan Church
Creation Date: 04/22/2025
This is the GUI
text box needs to be self (idk why)
To do: Implement script conversion functions
'''

#Import
import sys# Only needed for access to command line arguments
from PyQt5.QtWidgets import (QApplication, QMainWindow, QPushButton, QHBoxLayout, QVBoxLayout, QWidget, 
                             QLabel, QComboBox, QTextEdit)
from PyQt5.QtCore import QSize
from PyQt5.QtGui import QFont
import brahmi, burmese, devanagari, grantha, khmer, roman, siddham, sinhala, thai

class MainWindow(QMainWindow):#Inherits from QMainWindow class
    def __init__(self):#constructor
        super().__init__()#ALWAYS required when you subclass a Qt class

        #Declaration
        self.current_input_script="Brahmi"
        self.current_output_script="Brahmi"
        #self.current_language="English"
        scripts=["Balinese",
                 "Brahmi",
                 "Burmese",
                 "Cyrillic",
                 "Devanagari",
                 "Eastern Nagari (Bengali-Assamese)",
                 "Grantha",
                 "Gujarati",
                 "Gurmukhi",
                 "Javanese",
                 "Kannada",
                 "Khmer",
                 "Lao",
                 "Malayalam",
                 "Modi",
                 "Odia",
                 "Pracalit",
                 "Roman",
                 "Saurashtra",
                 "Sharada",
                 "Siddham",
                 "Sinhala",
                 "Soyombo",
                 "Tai Tham",
                 "Tamil",
                 "Telugu",
                 "Thai",
                 "Tibetan",
                 "Tirhuta"]#List of scripts

        #Window Setup
        self.setWindowTitle("Brahmic Script Converter")
        self.setMinimumSize(QSize(1200,1000))#Set Window Size
        #self.setWindowIcon(QIcon("url"))#Set Window Icon (doesn't work on Linux?)
        
        #Create layouts (refer to app_layout_stack.py and stacked layout demo)
        layout_window = QHBoxLayout()#Create Horizontal Layout for window
        layout_left=QVBoxLayout()#Layout for left side
        layout_middle=QVBoxLayout()#Layout for Middle
        layout_right=QVBoxLayout()#Layout for right side

        #Fonts
        left_font=QFont()
        left_font.setPointSize(20)#Set font size
        middle_font=QFont()
        middle_font.setPointSize(16)#Set font size

        #Left Layout (Input)
        left_label=QLabel("Input Script")#Label (see label.py)
        left_label.setFont(left_font)
        input_script=QComboBox()#Drop down list (see app_widget.py)
        input_script.setFont(left_font)
        input_script.addItems(scripts)#Add list of scripts to combo box
        input_script.setCurrentText("Brahmi")#Set default combo box script
        input_script.currentTextChanged.connect(self.input_script_changed)
        self.input_text = QTextEdit(self,
			plainText="Input text",
			acceptRichText= False,
			readOnly=False,
			)#Text box (see textbox.py)
        self.input_text.setFont(left_font)
        layout_left.addWidget(left_label)
        layout_left.addWidget(input_script)
        layout_left.addWidget(self.input_text)

        #Middle Layout
        middle_lable=QLabel("Select language")#Label
        middle_lable.setFont(middle_font)
        language=QComboBox()#Drop down list
        language.setFont(middle_font)
        language.addItems(["English","Swedish"])
        language.currentTextChanged.connect(self.language_changed)
        button=QPushButton("Convert")#Button (see hello_world.py)
        button.setCheckable(True)
        button.clicked.connect(self.button_clicked)
        button.setFont(middle_font)
        layout_middle.addWidget(middle_lable)
        layout_middle.addWidget(language)
        layout_middle.addWidget(button)

        #Right Layout (Output)
        right_label=QLabel("Output Script")#Label
        right_label.setFont(left_font)#Set font (same as left)
        output_script=QComboBox()#Drop down list
        output_script.setFont(left_font)
        output_script.addItems(scripts)
        output_script.setCurrentText("Brahmi")#Set default combo box script
        output_script.currentTextChanged.connect(self.output_script_changed)
        self.output_text = QTextEdit(self,
			acceptRichText= False,
			readOnly=False,
			)#Text box
        self.output_text.setFont(left_font)
        layout_right.addWidget(right_label)
        layout_right.addWidget(output_script)
        layout_right.addWidget(self.output_text)

        #Add layouts
        layout_window.addLayout(layout_left)
        layout_window.addLayout(layout_middle)
        layout_window.addLayout(layout_right)

        widget = QWidget()
        widget.setLayout(layout_window)
        self.setCentralWidget(widget)

    def button_clicked(self):#Convert button clicked
        ANCESTRY = {
            "Brahmi": ["Brahmi"],
            "Burmese": ["Burmese", "Brahmi"],
            "Khmer": ["Khmer", "Brahmi"],
            "Thai": ["Thai", "Khmer", "Brahmi"],
            "Grantha": ["Grantha", "Brahmi"],
            "Sinhala": ["Sinhala", "Grantha", "Brahmi"],
            "Siddham": ["Siddham", "Brahmi"],
            "Devanagari": ["Devanagari", "Siddham", "Brahmi"],
            "Roman": ["Roman", "Brahmi"],
        }#Ancestral path of each script
        STEP = {
            #Brahmi
            ("Brahmi", "Burmese"): brahmi.to_Bu,
            ("Brahmi", "Grantha"): brahmi.to_Gr,
            ("Brahmi", "Khmer"): brahmi.to_Kh,
            ("Brahmi", "Roman"): brahmi.to_Ro,
            ("Brahmi", "Siddham"): brahmi.to_Si,

            #Burmese
            ("Burmese", "Brahmi"): burmese.to_Br,

            #Devanagari
            ("Devanagari", "Siddham"): devanagari.to_Si,

            #Grantha
            ("Grantha", "Brahmi"): grantha.to_Br,
            ("Grantha", "Sinhala"): grantha.to_Sin,

            #Khmer
            ("Khmer", "Brahmi"): khmer.to_Br,
            ("Khmer", "Thai"): lambda t: khmer.to_Th(t, "Sanskrit"),

            #Roman
            ("Roman", "Brahmi"): roman.to_Br,

            #Siddham
            ("Siddham", "Brahmi"): siddham.to_Br,
            ("Siddham", "Devanagari"): siddham.to_De,

            #Sinhala
            ("Sinhala", "Grantha"): sinhala.to_Gr,

            #Thai
            ("Thai", "Khmer"): thai.to_Kh,
        }

        def convert(text, src, dst):
            if src == dst:
                return text

            src_path = ANCESTRY[src]
            dst_path = ANCESTRY[dst]

            # Find lowest common ancestor
            lca = next(s for s in src_path if s in dst_path)

            # ---- UPWARD: src → lca ----
            i = src_path.index(lca)
            for a, b in zip(src_path[:i], src_path[1:i+1]):
                if (a, b) not in STEP:
                    raise RuntimeError(f"No conversion step for {a} → {b}")
                text = STEP[(a, b)](text)

            # ---- DOWNWARD: lca → dst ----
            j = dst_path.index(lca)
            down_path = list(reversed(dst_path[:j+1]))

            for a, b in zip(down_path, down_path[1:]):
                if (a, b) not in STEP:
                    raise RuntimeError(f"No conversion step for {a} → {b}")
                text = STEP[(a, b)](text)

            return text
        
        try:
            result = convert(
                self.input_text.toPlainText(),
                self.current_input_script,
                self.current_output_script
            )
            self.output_text.setPlainText(result)
        except Exception as e:
            print(e)


    def input_script_changed(self,s):#s is a string from the combo box
        self.current_input_script=s

    def output_script_changed(self,s):#s is a string
        self.current_output_script=s

    def language_changed(self,s):#s is a string
        self.current_language=s
        #print(self.current_language)#Placeholder

app = QApplication(sys.argv)#Create QApplication instance (app object)
window = MainWindow()#Create QT widget as main window
window.show()#Show window (windows are HIDDEN by default)
app.exec()#Start event loop