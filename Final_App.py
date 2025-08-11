# -*- coding: utf-8 -*-
"""
Created on Mon Nov  6 15:45:29 2023

@author: user
"""

import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk  # pip install pillow
from tkinter.filedialog import askopenfilename
import os
import cv2
import speech_recognition as sr
import time
import cv2
import numpy as np
import os
import HandTrackingModule as htm
from flask import Blueprint, render_template
from tensorflow.keras.models import load_model
import keyboard
import pygame
import time
from PIL import Image, ImageTk
import tkinter as tk
import cv2
import os
# Importing Libraries

import numpy as np

import cv2
import os, sys
import time
import operator

from string import ascii_uppercase

import tkinter as tk
from PIL import Image, ImageTk

from hunspell import Hunspell
import enchant

from keras.models import model_from_json

os.environ["THEANO_FLAGS"] = "device=cuda, assert_no_cpu_op=True"

VirtualPainter = Blueprint("HandTrackingModule", __name__, static_folder="static",template_folder="templates")


class FirstPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        
        load = Image.open("img1.jpg")
        photo = ImageTk.PhotoImage(load)
        label = tk.Label(self, image=photo)
        label.image=photo
        label.place(x=0,y=0)
        
        border = tk.LabelFrame(self, text='Login', bg='ivory', bd = 10, font=("Arial", 20))
        border.pack(fill="both", expand="yes", padx = 150, pady=150)
        
        L1 = tk.Label(border, text="Username", font=("Arial Bold", 15), bg='ivory')
        L1.place(x=50, y=20)
        T1 = tk.Entry(border, width = 30, bd = 5)
        T1.place(x=180, y=20)
        
        L2 = tk.Label(border, text="Password", font=("Arial Bold", 15), bg='ivory')
        L2.place(x=50, y=80)
        T2 = tk.Entry(border, width = 30, show='*', bd = 5)
        T2.place(x=180, y=80)
        
        def verify():
            try:
                with open("credential.txt", "r") as f:
                    info = f.readlines()
                    i  = 0
                    for e in info:
                        u, p =e.split(",")
                        if u.strip() == T1.get() and p.strip() == T2.get():
                            controller.show_frame(SecondPage)
                            i = 1
                            break
                    if i==0:
                        messagebox.showinfo("Error", "Please provide correct username and password!!")
            except:
                messagebox.showinfo("Error", "Please provide correct username and password!!")
         
        B1 = tk.Button(border, text="Submit", font=("Arial", 15), command=verify)
        B1.place(x=320, y=115)
        
        def register():
            window = tk.Tk()
            window.resizable(0,0)
            window.configure(bg="deep sky blue")
            window.title("Register")
            l1 = tk.Label(window, text="Username:", font=("Arial",15), bg="deep sky blue")
            l1.place(x=10, y=10)
            t1 = tk.Entry(window, width=30, bd=5)
            t1.place(x = 200, y=10)
            
            l2 = tk.Label(window, text="Password:", font=("Arial",15), bg="deep sky blue")
            l2.place(x=10, y=60)
            t2 = tk.Entry(window, width=30, show="*", bd=5)
            t2.place(x = 200, y=60)
            
            l3 = tk.Label(window, text="Confirm Password:", font=("Arial",15), bg="deep sky blue")
            l3.place(x=10, y=110)
            t3 = tk.Entry(window, width=30, show="*", bd=5)
            t3.place(x = 200, y=110)
            
            def check():
                if t1.get()!="" or t2.get()!="" or t3.get()!="":
                    if t2.get()==t3.get():
                        with open("credential.txt", "a") as f:
                            f.write(t1.get()+","+t2.get()+"\n")
                            messagebox.showinfo("Welcome","You are registered successfully!!")
                    else:
                        messagebox.showinfo("Error","Your password didn't get match!!")
                else:
                    messagebox.showinfo("Error", "Please fill the complete field!!")
                    
            b1 = tk.Button(window, text="Sign in", font=("Arial",15), bg="#ffc22a", command=check)
            b1.place(x=170, y=150)
            
            window.geometry("470x220")
            window.mainloop()
            
        B2 = tk.Button(self, text="Register", bg = "dark orange", font=("Arial",15), command=register)
        B2.place(x=1000, y=20)

class SecondPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        
        load = Image.open("img2.jpg")
        photo = ImageTk.PhotoImage(load)
        label = tk.Label(self, image=photo)
        label.image=photo
        label.place(x=0,y=0)
        
        l1 = tk.Label(self, text="Welcome to the Application", font=("Arial",25), bg="deep sky blue")
        l1.place(x=10, y=10)

        k=tk.Button(self,text="Audio to Sign", command=self.AudioTosign, bg="blue"  ,fg="white"  ,width=20  ,height=1,font=('times', 20, 'italic bold underline'))
        k.place(x=600,y=100)        
        
              
        k=tk.Button(self,text="Sign to Text", command=lambda: controller.show_frame(SecondPage), bg="blue"  ,fg="white"  ,width=20  ,height=1,font=('times', 20, 'italic bold underline'))
        k.place(x=600,y=200)
        
        t=tk.Button(self,text="Write on Air", command=self.WriteonAir, bg="blue"  ,fg="white"  ,width=20  ,height=1,font=('times', 20, 'italic bold underline'))
        t.place(x=600,y=300)
        
        Button = tk.Button(self, text="Home",bg = "dark orange", font=("Arial", 15), command=lambda: controller.show_frame(FirstPage))
        Button.place(x=1100, y=50)
    
    
        
        

    @VirtualPainter.route("/feature")
    def strt(self):
        ############## Color Attributes ###############
        WHITE = (255, 255, 255)
        BLACK = (0,0,0)
        RED = (0,0,255)
        YELLOW = (0,255,255)
        GREEN = (0,255,0)
        BACKGROUND = (255,255,255)
        FORGROUND = (0,255,0)
        BORDER = (0,255,0)
        lastdrawColor = (0,0,1)
        drawColor = (0,0,255)
        BOUNDRYINC = 5
        
        ############## CV2 Attributes ###############
        cap = cv2.VideoCapture(0)
        width, height = 1280, 720
        cap.set(3, width)          #640, 1280
        cap.set(4, height)         #480, 720
        imgCanvas = np.zeros((height,width,3), np.uint8)

        ############## PyGame Attributes ###############
        pygame.init()
        FONT = pygame.font.SysFont('freesansbold.tff', 18)
        DISPLAYSURF = pygame.display.set_mode((width, height),flags=pygame.HIDDEN)
        pygame.display.set_caption("Digit Board")
        number_xcord = []
        number_ycord = []

        ############## Header Files Attributes ###############
        folderPath = "header"
        myList = os.listdir(folderPath)
        overlayList = []

        for imPath in myList:
            image = cv2.imread(f'{folderPath}/{imPath}')
            overlayList.append(image)
        header = overlayList[0]

        ############## Predication Model Attributes ###############
        label=""
        PREDICT = "off"
        AlphaMODEL = load_model("bModel.h5")
        NumMODEL = load_model("bestmodel.h5")
        AlphaLABELS = { 0: 'a', 1: 'b', 2: 'c', 3: 'd', 4: 'e', 5: 'f', 6: 'g', 7: 'h', 8: 'i', 9: 'j',
        10: 'k', 11: 'l', 12: 'm', 13: 'n', 14: 'o', 15: 'p', 16: 'q', 17: 'r', 18: 's', 19: 't',
        20: 'u', 21: 'v', 22: 'w', 23: 'x', 24: 'y', 25: 'z', 26: ''}
        NumLABELS = {0:'0', 1: '1',
        2: '2', 3: '3',
        4: '4', 5: '5',
        6: '6', 7: '7',
        8: '8', 9: '9'}
        rect_min_x, rect_max_x = 0,0
        rect_min_y, rect_max_y = 0,0

        ############## HandDetection Attributes ###############
        detector = htm.handDetector(detectionCon=0.85)
        xp , yp = 0, 0
        brushThickness = 15
        eraserThickness = 30
        modeValue = "OFF"
        modeColor = RED

        while True:
            SUCCESS, img = cap.read()
            img = cv2.flip(img,1)

            img = detector.findHands(img)
            lmList = detector.findPosition(img, draw=False)
            cv2.putText(img,"Press A for Alphabate Recognisition Mode ",(0,145),3,0.5,(255,255,0),1,cv2.LINE_AA)
            cv2.putText(img,"Press N for Digit Recognisition Mode ",(0,162),3,0.5,(255,255,0),1,cv2.LINE_AA)
            cv2.putText(img,"Press O for Turn Off Recognisition Mode ",(0,179),3,0.5,(255,255,0),1,cv2.LINE_AA)
            cv2.putText(img,f'{"RECOGNISITION IS "}{modeValue}',(0,196),3,0.5,modeColor,1,cv2.LINE_AA)

            if keyboard.is_pressed('a'):
                if PREDICT!="alpha":
                    PREDICT = "alpha"
                    modeValue, modeColor = "ALPHABATES", GREEN
            
            if keyboard.is_pressed('n'):
                if PREDICT!="num":
                    PREDICT = "num"
                    modeValue, modeColor = "NUMBER", YELLOW
            
            if keyboard.is_pressed('o'):
                if PREDICT!="off":
                    PREDICT = "off"
                    modeValue, modeColor = "OFF", RED

                xp , yp = 0, 0
                label=""
                rect_min_x, rect_max_x = 0,0
                rect_min_y, rect_max_y = 0,0
                number_xcord = []
                number_ycord = []
                time.sleep(0.5)
                

            if len(lmList)>0:

                x1,y1 = lmList[8][1:]
                x2,y2 = lmList[12][1:]

                fingers = detector.fingersUp()
                # print(fingers)

                if fingers[1] and fingers[2]:

                    #add

                    number_xcord = sorted(number_xcord)
                    number_ycord = sorted(number_ycord)

                    if(len(number_xcord) > 0 and len(number_ycord)>0 and PREDICT!="off"):
                        if drawColor!=(0,0,0) and lastdrawColor != (0,0,0):
                            rect_min_x, rect_max_x = max(number_xcord[0]-BOUNDRYINC, 0), min(width, number_xcord[-1]+BOUNDRYINC)
                            rect_min_y, rect_max_y = max(0, number_ycord[0]-BOUNDRYINC), min(number_ycord[-1]+BOUNDRYINC, height)
                            number_xcord = []
                            number_ycord = []

                            img_arr = np.array(pygame.PixelArray(DISPLAYSURF))[rect_min_x:rect_max_x,rect_min_y:rect_max_y].T.astype(np.float32) 

                            cv2.rectangle(imgCanvas,(rect_min_x,rect_min_y),(rect_max_x,rect_max_y),BORDER,3)
                            image = cv2.resize(img_arr, (28,28))
                            # cv2.imshow("Tmp",image)
                            image = np.pad(image, (10,10), 'constant' , constant_values =0)
                            image = cv2.resize(image,(28,28))/255
                            # cv2.imshow("Tmp",image)
                            
                            if PREDICT == "alpha":
                                label = str(AlphaLABELS[np.argmax(AlphaMODEL.predict(image.reshape(1,28,28,1)))])
                            if PREDICT == "num":
                                label = str(NumLABELS[np.argmax(NumMODEL.predict(image.reshape(1,28,28,1)))])
                            pygame.draw.rect(DISPLAYSURF,BLACK,(0,0,width,height))

                            cv2.rectangle(imgCanvas,(rect_min_x+50,rect_min_y-20),(rect_min_x,rect_min_y),BACKGROUND,-1)
                            cv2.putText(imgCanvas,label,(rect_min_x,rect_min_y-5),3,0.5,FORGROUND,1,cv2.LINE_AA)
                        else:
                            number_xcord = []
                            number_ycord = []

                    xp, yp = 0, 0
                    if y1<125:
                        lastdrawColor = drawColor
                        if 0 < x1 < 200:
                            imgCanvas = np.zeros((height,width,3), np.uint8)
                        elif 210 < x1 < 320:
                            header = overlayList[0]
                            drawColor = (0,0,255)
                        elif 370 < x1 < 470:
                            header = overlayList[1]
                            drawColor = (0,255,255)
                        elif 520 < x1 < 630:
                            header = overlayList[2]
                            drawColor = (0,255,0)
                        elif 680 < x1 < 780:
                            header = overlayList[3]
                            drawColor = (255,0,0)
                        elif 890 < x1 < 1100:
                            header = overlayList[4]
                            drawColor = (0,0,0)
                        elif 1160 < x1 < 1250:
                            cap.release()
                            cv2.destroyAllWindows()
                            return render_template("index.html")
                            quit()

                    cv2.rectangle(img, (x1,y1-25), (x2,y2+25), drawColor, cv2.FILLED)


                elif fingers[1] and fingers[2] == False:

                    #add
                    number_xcord.append(x1)
                    number_ycord.append(y1)
                    #addEnd


                    cv2.circle(img, (x1,y1-15), 15, drawColor, cv2.FILLED)
                    if xp == 0 and yp == 0:
                        xp, yp = x1, y1

                    if drawColor == (0, 0, 0):
                        cv2.line(img, (xp,yp), (x1,y1), drawColor, eraserThickness)
                        cv2.line(imgCanvas, (xp,yp), (x1,y1), drawColor, eraserThickness)
                    else:
                        cv2.line(img, (xp,yp), (x1,y1), drawColor, brushThickness)
                        cv2.line(imgCanvas, (xp,yp), (x1,y1), drawColor, brushThickness)
                        pygame.draw.line(DISPLAYSURF, WHITE, (xp,yp), (x1,y1), brushThickness)
                    xp, yp = x1, y1
                else:
                    xp, yp = 0, 0

            imgGray = cv2.cvtColor(imgCanvas, cv2.COLOR_BGR2GRAY)
            _, imgInv = cv2.threshold(imgGray, 50, 255, cv2.THRESH_BINARY_INV)
            imgInv = cv2.cvtColor(imgInv, cv2.COLOR_GRAY2BGR)
            img = cv2.bitwise_and(img, imgInv)
            img = cv2.bitwise_or(img, imgCanvas)
            
            img[0:132,0:1280] = header
            pygame.display.update()
            # cv2.imshow("Paint",imgCanvas)
            cv2.imshow("Image",img)
            cv2.waitKey(1)

            
                
       
    def WriteonAir(self):
        self.strt()
        
    def recognize_speech(self):
        recognizer = sr.Recognizer()

        with sr.Microphone() as source:
            print("Speak any word that you want to convert to sign language:")
            audio = recognizer.listen(source)
            print("Listening...")

        try:
            text = recognizer.recognize_google(audio)
            print(f"Recognized text: {text}")
            return text.lower()
        except sr.UnknownValueError:
            print("Could not understand audio")
            return None
        except sr.RequestError:
            print("Could not request results; check your network connection")
            return None

    # Function to convert text to sign language images
    def text_to_sign_language(self, text):
        output_frames = []

        for word in text.split():
            for letter in word:
                letter_image_path = f"C:\\signs/{letter.upper()}.png"
                if os.path.exists(letter_image_path):
                    image = cv2.imread(letter_image_path)
                    output_frames.append(image)
                else:
                    return None

            # Adding a pause of 3 seconds for each space
            output_frames.append(None)  # Adding None for space

        return output_frames

    # Function to trigger the feature in the backend
    def run_feature(self,feature_name):
        if feature_name == "Audio to Sign":
            text = self.recognize_speech()
            if text is None:
                print("Sorry! This system did not understand your input.")
                text = "NONE"

            frames = self.text_to_sign_language(text)

            if frames is None:
                print("Sorry! This system accepts only alphabets and can't be converted to sign language.")
            else:
                for frame in frames:
                    if frame is not None:
                        cv2.imshow("Sign Language", frame)
                        cv2.waitKey(1000)  # Display each frame for 1 second
                    else:
                        cv2.waitKey(3000)  # Pause for 3 seconds when encountering a space
        else:
            print(f"Running {feature_name} feature in the backend.")

    # Run the feature directly without any window
    
    
    
    def AudioTosign(self):
        self.run_feature("Audio to Sign")
        

class ThirdPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.hs = Hunspell('en_US')
        self.vs = cv2.VideoCapture(0)
        self.current_image = None
        self.current_image2 = None
        self.json_file = open("Models\model_new.json", "r")
        self.model_json = self.json_file.read()
        self.json_file.close()

        self.loaded_model = model_from_json(self.model_json)
        self.loaded_model.load_weights("Models\model_new.h5")

        self.json_file_dru = open("Models\model-bw_dru.json" , "r")
        self.model_json_dru = self.json_file_dru.read()
        self.json_file_dru.close()

        self.loaded_model_dru = model_from_json(self.model_json_dru)
        self.loaded_model_dru.load_weights("Models\model-bw_dru.h5")
        self.json_file_tkdi = open("Models\model-bw_tkdi.json" , "r")
        self.model_json_tkdi = self.json_file_tkdi.read()
        self.json_file_tkdi.close()

        self.loaded_model_tkdi = model_from_json(self.model_json_tkdi)
        self.loaded_model_tkdi.load_weights("Models\model-bw_tkdi.h5")
        self.json_file_smn = open("Models\model-bw_smn.json" , "r")
        self.model_json_smn = self.json_file_smn.read()
        self.json_file_smn.close()

        self.loaded_model_smn = model_from_json(self.model_json_smn)
        self.loaded_model_smn.load_weights("Models\model-bw_smn.h5")

        self.ct = {}
        self.ct['blank'] = 0
        self.blank_flag = 0

        for i in ascii_uppercase:
          self.ct[i] = 0
        
        print("Loaded model from disk")

        self.root = tk.Tk()
        self.root.title("Sign Language To Text Conversion")
        self.root.protocol('WM_DELETE_WINDOW', self.destructor)
        self.root.geometry("900x900")

        self.panel = tk.Label(self.root)
        self.panel.place(x = 100, y = 10, width = 580, height = 580)
        
        self.panel2 = tk.Label(self.root) # initialize image panel
        self.panel2.place(x = 400, y = 65, width = 275, height = 275)

        self.T = tk.Label(self.root)
        self.T.place(x = 60, y = 5)
        self.T.config(text = "Sign Language To Text Conversion", font = ("Courier", 30, "bold"))

        self.panel3 = tk.Label(self.root) # Current Symbol
        self.panel3.place(x = 500, y = 540)

        self.T1 = tk.Label(self.root)
        self.T1.place(x = 10, y = 540)
        self.T1.config(text = "Character :", font = ("Courier", 30, "bold"))

        self.panel4 = tk.Label(self.root) # Word
        self.panel4.place(x = 220, y = 595)

        self.T2 = tk.Label(self.root)
        self.T2.place(x = 10,y = 595)
        self.T2.config(text = "Word :", font = ("Courier", 30, "bold"))

        self.panel5 = tk.Label(self.root) # Sentence
        self.panel5.place(x = 350, y = 645)

        self.T3 = tk.Label(self.root)
        self.T3.place(x = 10, y = 645)
        self.T3.config(text = "Sentence :",font = ("Courier", 30, "bold"))

        self.T4 = tk.Label(self.root)
        self.T4.place(x = 250, y = 690)
        self.T4.config(text = "Suggestions :", fg = "red", font = ("Courier", 30, "bold"))

        self.bt1 = tk.Button(self.root, command = self.action1, height = 0, width = 0)
        self.bt1.place(x = 26, y = 745)

        self.bt2 = tk.Button(self.root, command = self.action2, height = 0, width = 0)
        self.bt2.place(x = 325, y = 745)

        self.bt3 = tk.Button(self.root, command = self.action3, height = 0, width = 0)
        self.bt3.place(x = 625, y = 745)


        self.str = ""
        self.word = " "
        self.current_symbol = "Empty"
        self.photo = "Empty"
        self.video_loop()


    def video_loop(self):
        ok, frame = self.vs.read()

        if ok:
            cv2image = cv2.flip(frame, 1)

            x1 = int(0.5 * frame.shape[1])
            y1 = 10
            x2 = frame.shape[1] - 10
            y2 = int(0.5 * frame.shape[1])

            cv2.rectangle(frame, (x1 - 1, y1 - 1), (x2 + 1, y2 + 1), (255, 0, 0) ,1)
            cv2image = cv2.cvtColor(cv2image, cv2.COLOR_BGR2RGBA)
            
            self.current_image = Image.fromarray(cv2image)
            imgtk = ImageTk.PhotoImage(image = self.current_image)

            self.panel.imgtk = imgtk
            #self.panel.config(image = imgtk)
            
            cv2image = cv2image[y1 : y2, x1 : x2]

            gray = cv2.cvtColor(cv2image, cv2.COLOR_BGR2GRAY)

            blur = cv2.GaussianBlur(gray, (5, 5), 2)

            th3 = cv2.adaptiveThreshold(blur, 255 ,cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 11, 2)

            ret, res = cv2.threshold(th3, 70, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
            
            self.predict(res)

            self.current_image2 = Image.fromarray(res)

            imgtk = ImageTk.PhotoImage(image = self.current_image2)

            self.panel2.imgtk = imgtk
            #self.panel2.config(image = imgtk)

            self.panel3.config(text = self.current_symbol, font = ("Courier", 30))

            self.panel4.config(text = self.word, font = ("Courier", 30))

            self.panel5.config(text = self.str,font = ("Courier", 30))

            predicts = self.hs.suggest(self.word)
            
            if(len(predicts) > 1):

                self.bt1.config(text = predicts[0], font = ("Courier", 20))

            else:

                self.bt1.config(text = "")

            if(len(predicts) > 2):

                self.bt2.config(text = predicts[1], font = ("Courier", 20))

            else:

                self.bt2.config(text = "")

            if(len(predicts) > 3):

                self.bt3.config(text = predicts[2], font = ("Courier", 20))

            else:

                self.bt3.config(text = "")


        self.root.after(5, self.video_loop)

    def predict(self, test_image):

        test_image = cv2.resize(test_image, (128, 128))

        result = self.loaded_model.predict(test_image.reshape(1, 128, 128, 1))


        result_dru = self.loaded_model_dru.predict(test_image.reshape(1 , 128 , 128 , 1))

        result_tkdi = self.loaded_model_tkdi.predict(test_image.reshape(1 , 128 , 128 , 1))

        result_smn = self.loaded_model_smn.predict(test_image.reshape(1 , 128 , 128 , 1))

        prediction = {}

        prediction['blank'] = result[0][0]

        inde = 1

        for i in ascii_uppercase:

            prediction[i] = result[0][inde]

            inde += 1

        #LAYER 1

        prediction = sorted(prediction.items(), key = operator.itemgetter(1), reverse = True)

        self.current_symbol = prediction[0][0]


        #LAYER 2

        if(self.current_symbol == 'D' or self.current_symbol == 'R' or self.current_symbol == 'U'):

        	prediction = {}

        	prediction['D'] = result_dru[0][0]
        	prediction['R'] = result_dru[0][1]
        	prediction['U'] = result_dru[0][2]

        	prediction = sorted(prediction.items(), key = operator.itemgetter(1), reverse = True)

        	self.current_symbol = prediction[0][0]

        if(self.current_symbol == 'D' or self.current_symbol == 'I' or self.current_symbol == 'K' or self.current_symbol == 'T'):

        	prediction = {}

        	prediction['D'] = result_tkdi[0][0]
        	prediction['I'] = result_tkdi[0][1]
        	prediction['K'] = result_tkdi[0][2]
        	prediction['T'] = result_tkdi[0][3]

        	prediction = sorted(prediction.items(), key = operator.itemgetter(1), reverse = True)

        	self.current_symbol = prediction[0][0]

        if(self.current_symbol == 'M' or self.current_symbol == 'N' or self.current_symbol == 'S'):

        	prediction1 = {}

        	prediction1['M'] = result_smn[0][0]
        	prediction1['N'] = result_smn[0][1]
        	prediction1['S'] = result_smn[0][2]

        	prediction1 = sorted(prediction1.items(), key = operator.itemgetter(1), reverse = True)

        	if(prediction1[0][0] == 'S'):

        		self.current_symbol = prediction1[0][0]

        	else:

        		self.current_symbol = prediction[0][0]
        
        if(self.current_symbol == 'blank'):

            for i in ascii_uppercase:
                self.ct[i] = 0

        self.ct[self.current_symbol] += 1

        if(self.ct[self.current_symbol] > 60):

            for i in ascii_uppercase:
                if i == self.current_symbol:
                    continue

                tmp = self.ct[self.current_symbol] - self.ct[i]

                if tmp < 0:
                    tmp *= -1

                if tmp <= 20:
                    self.ct['blank'] = 0

                    for i in ascii_uppercase:
                        self.ct[i] = 0
                    return

            self.ct['blank'] = 0

            for i in ascii_uppercase:
                self.ct[i] = 0

            if self.current_symbol == 'blank':

                if self.blank_flag == 0:
                    self.blank_flag = 1

                    if len(self.str) > 0:
                        self.str += " "

                    self.str += self.word

                    self.word = ""

            else:

                if(len(self.str) > 16):
                    self.str = ""

                self.blank_flag = 0

                self.word += self.current_symbol

    def action1(self):

    	predicts = self.hs.suggest(self.word)

    	if(len(predicts) > 0):

            self.word = ""

            self.str += " "

            self.str += predicts[0]

    def action2(self):

    	predicts = self.hs.suggest(self.word)

    	if(len(predicts) > 1):
            self.word = ""
            self.str += " "
            self.str += predicts[1]

    def action3(self):

    	predicts = self.hs.suggest(self.word)

    	if(len(predicts) > 2):
            self.word = ""
            self.str += " "
            self.str += predicts[2]

    def action4(self):

    	predicts = self.hs.suggest(self.word)

    	if(len(predicts) > 3):
            self.word = ""
            self.str += " "
            self.str += predicts[3]

    def action5(self):

    	predicts = self.hs.suggest(self.word)

    	if(len(predicts) > 4):
            self.word = ""
            self.str += " "
            self.str += predicts[4]
            
    def destructor(self):

        print("Closing Application...")

        self.root.destroy()
        self.vs.release()
        cv2.destroyAllWindows()
    

        
class Application(tk.Tk):
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)
        
        #creating a window
        window = tk.Frame(self)
        window.pack()
        
        window.grid_rowconfigure(0, minsize = 800)
        window.grid_columnconfigure(0, minsize = 1300)
        
        self.frames = {}
        for F in (FirstPage, SecondPage, ThirdPage):
            frame = F(window, self)
            self.frames[F] = frame
            frame.grid(row = 0, column=0, sticky="nsew")
            
        self.show_frame(FirstPage)
        
    def show_frame(self, page):
        frame = self.frames[page]
        frame.tkraise()
        self.title("Application")
            
app = Application()
app.maxsize(1300,800)
app.mainloop()