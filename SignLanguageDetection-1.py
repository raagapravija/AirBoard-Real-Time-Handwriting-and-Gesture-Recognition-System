
"""
Created on Tue Nov  7 21:05:02 2023

@author: user
"""

from tkinter import *
from PIL import Image, ImageTk
import cv2
from tkinter import filedialog
import mediapipe as mp
import pyttsx3
import tkinter as tk
from PIL import Image as Img
from PIL import ImageTk
import os
import cv2
import speech_recognition as sr
import time
from tkinter import *
import numpy as np
import HandTrackingModule as htm
from flask import Blueprint, render_template
from tensorflow.keras.models import load_model
import keyboard
import pygame
os.environ["THEANO_FLAGS"] = "device=cuda, assert_no_cpu_op=True"

VirtualPainter = Blueprint("HandTrackingModule", __name__, static_folder="static",template_folder="templates")


win = tk.Tk()
width=win.winfo_screenwidth()
height=win.winfo_screenheight()
win.geometry("%dx%d" % (width, height))
win.configure(bg="#FFFFF7")
win.title('Sign Language Detection in Multimode')

global img,finalImage,finger_tips,thumb_tip,cap, image, rgb, hand, results, _, w, \
       h,status,mpDraw,mpHands,hands,label1,btn,btn2

cap=None

Label(win,text='Welcome to the Sign Language Application',font=('Helvatica',18,'italic'),bd=5,bg='orange',fg='white',relief=SOLID,width=200 )\
     .pack(pady=15,padx=300)

def wine():
    global finger_tips, thumb_tip, mpDraw, mpHands, cap, w, h, hands, label1, check, img
    finger_tips = [8, 12, 16, 20]
    thumb_tip = 4
    w = 500
    h = 400

    if cap:
        cap.release()  # Release the previous video capture

    label1 = Label(win, width=w, height=h, bg="#FFFFF7")
    label1.place(x=40, y=200)
    mpHands = mp.solutions.hands
    hands = mpHands.Hands()
    mpDraw = mp.solutions.drawing_utils
    cap = cv2.VideoCapture(0)


###########################################Detection##########################################
def live():
    global v
    global upCount
    global cshow,img
    cshow=0
    upCount = StringVar()
    _, img = cap.read()

    img = cv2.resize(img, (w, h))
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)
    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:
            lm_list = []
            for id, lm in enumerate(hand.landmark):
                lm_list.append(lm)
            finger_fold_status = []

            for tip in finger_tips:
                x, y = int(lm_list[tip].x * w), int(lm_list[tip].y * h)
                if lm_list[tip].x < lm_list[tip - 2].x:
                    finger_fold_status.append(True)
                else:
                    finger_fold_status.append(False)

            print(finger_fold_status)
            x, y = int(lm_list[8].x * w), int(lm_list[8].y * h)
            print(x, y)
            # stop
            if lm_list[4].y < lm_list[2].y and lm_list[8].y < lm_list[6].y and lm_list[12].y < lm_list[10].y and \
                    lm_list[16].y < lm_list[14].y and lm_list[20].y < lm_list[18].y and lm_list[17].x < lm_list[0].x < \
                    lm_list[5].x:
                cshow = 'STOP ! Dont move.'
                upCount.set('STOP ! Dont move.')
                print('STOP ! Dont move.')
            # okay
            elif lm_list[4].y < lm_list[2].y and lm_list[8].y > lm_list[6].y and lm_list[12].y < lm_list[10].y and \
                    lm_list[16].y < lm_list[14].y and lm_list[20].y < lm_list[18].y and lm_list[17].x < lm_list[0].x < \
                    lm_list[5].x:
                cshow = 'Perfect , You did  a great job.'
                print('Perfect , You did  a great job.')
                upCount.set('Perfect , You did  a great job.')

            # spidey
            elif lm_list[4].y < lm_list[2].y and lm_list[8].y < lm_list[6].y and lm_list[12].y > lm_list[10].y and \
                    lm_list[16].y > lm_list[14].y and lm_list[20].y < lm_list[18].y and lm_list[17].x < lm_list[0].x < \
                    lm_list[5].x:
                cshow = 'Good to see you.'
                print(' Good to see you. ')
                upCount.set('Good to see you.')

            # Point
            elif lm_list[8].y < lm_list[6].y and lm_list[12].y > lm_list[10].y and \
                    lm_list[16].y > lm_list[14].y and lm_list[20].y > lm_list[18].y:
                upCount.set('You Come here.')
                print("You Come here.")
                cshow = 'You Come here.'

            # Victory
            elif lm_list[8].y < lm_list[6].y and lm_list[12].y < lm_list[10].y and \
                    lm_list[16].y > lm_list[14].y and lm_list[20].y > lm_list[18].y:
                upCount.set('Yes , we won.')
                print("Yes , we won.")
                cshow = 'Yes , we won.'

            # Left
            elif lm_list[4].y < lm_list[2].y and lm_list[8].x < lm_list[6].x and lm_list[12].x > lm_list[10].x and \
                    lm_list[16].x > lm_list[14].x and lm_list[20].x > lm_list[18].x and lm_list[5].x < lm_list[0].x:
                upCount.set('Move Left')
                print(" MOVE LEFT")
                cshow = 'Move Left'
            # Right
            elif lm_list[4].y < lm_list[2].y and lm_list[8].x > lm_list[6].x and lm_list[12].x < lm_list[10].x and \
                    lm_list[16].x < lm_list[14].x and lm_list[20].x < lm_list[18].x:
                upCount.set('Move Right')
                print("Move RIGHT")
                cshow = 'Move Right'
            if all(finger_fold_status):
                # like
                if lm_list[thumb_tip].y < lm_list[thumb_tip - 1].y < lm_list[thumb_tip - 2].y and lm_list[0].x < lm_list[3].y:
                    print("I like it")
                    upCount.set('I Like it')
                    cshow = 'I Like it'
                # Dislike
                elif lm_list[thumb_tip].y > lm_list[thumb_tip - 1].y > lm_list[thumb_tip - 2].y and lm_list[0].x < lm_list[3].y:
                    upCount.set('I dont like it.')
                    print(" I dont like it.")
                    cshow = 'I dont like it.'

            mpDraw.draw_landmarks(rgb, hand, mpHands.HAND_CONNECTIONS)
        cv2.putText(rgb, f'{cshow}', (10, 50),
                cv2.FONT_HERSHEY_COMPLEX, .75, (0, 255, 255), 2)

    image = Img.fromarray(rgb)
    finalImage = ImageTk.PhotoImage(image)
    label1.configure(image=finalImage)
    label1.image = finalImage
    win.after(1, live)
    crr=Label(win,text='Current Status :',font=('Helvetica',18,'bold'),bd=5,bg='gray',width=15,fg='#232224',relief=GROOVE )
    status = Label(win,textvariable=upCount,font=('Helvetica',18,'bold'),bd=5,bg='gray',width=50,fg='#232224',relief=GROOVE )

    status.place(x=400,y=700)
    crr.place(x=120,y=700)
    

def voice():

    engine = pyttsx3.init()
    engine.say((upCount.get()))
    engine.runAndWait()

def video():
    global cap, ex, label1

    if cap:
        cap.release()  # Release the previous video capture

    filename = filedialog.askopenfilename(initialdir="/", title="Select file ",
                                          filetypes=(("mp4 files", ".mp4"), ("all files", ".")))
    cap = cv2.VideoCapture(filename)
    w = 500
    h = 400
    label1 = Label(win, width=w, height=h, relief=GROOVE)
    label1.place(x=40, y=200)
    live()

def strt():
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
        image1 = cv2.imread(f'{folderPath}/{imPath}')
        overlayList.append(image1)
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

global blank_flag
global str1
global word
global vs
global root
global panel, panel2,panel3,panel4,panel5
global hs
global loaded_model
global current_symbol
global photo
global bt1, bt2, bt3
global loaded_model_dru
global loaded_model_tkdi
global loaded_model_smn
global ct
global  current_image, current_image2

str1 = ""
word = " "


current_symbol = "Empty"
photo = "Empty"
hs = Hunspell('en_US')
vs = cv2.VideoCapture(0)
current_image = None
current_image2 = None

json_file = open("Models\model_new.json", "r")
model_json = json_file.read()
json_file.close()

loaded_model = model_from_json(model_json)
loaded_model.load_weights("Models\model_new.h5")

json_file_dru = open("Models\model-bw_dru.json" , "r")
model_json_dru = json_file_dru.read()
json_file_dru.close()

loaded_model_dru = model_from_json(model_json_dru)
loaded_model_dru.load_weights("Models\model-bw_dru.h5")
json_file_tkdi = open("Models\model-bw_tkdi.json" , "r")
model_json_tkdi = json_file_tkdi.read()
json_file_tkdi.close()

loaded_model_tkdi = model_from_json(model_json_tkdi)
loaded_model_tkdi.load_weights("Models\model-bw_tkdi.h5")
json_file_smn = open("Models\model-bw_smn.json" , "r")
model_json_smn = json_file_smn.read()
json_file_smn.close()

loaded_model_smn = model_from_json(model_json_smn)
loaded_model_smn.load_weights("Models\model-bw_smn.h5")

ct = {}
ct['blank'] = 0
blank_flag = 0

def stotext():
    global hs    
    global vs
    global root
    global panel, panel2,panel3,panel4,panel5
    global blank_flag
    global str1
    global word
    global loaded_model
    global current_symbol
    global photo
    global bt1, bt2, bt3
    global loaded_model_dru
    global loaded_model_tkdi
    global loaded_model_smn
    global ct
    global current_image, current_image2

    for i in ascii_uppercase:
      ct[i] = 0
    
    print("Loaded model from disk")
    root = tk.Tk()
    root.title("Sign Language To Text Conversion")
    root.protocol('WM_DELETE_WINDOW', destructor)
    root.geometry("900x900")

    panel = tk.Label(root)
    panel.place(x = 100, y = 10, width = 580, height = 580)
    
    panel2 = tk.Label(root) # initialize image panel
    panel2.place(x = 400, y = 65, width = 275, height = 275)

    T = tk.Label(root)
    T.place(x = 60, y = 5)
    T.config(text = "Sign Language To Text Conversion", font = ("Courier", 30, "bold"))

    panel3 = tk.Label(root) # Current Symbol
    panel3.place(x = 500, y = 540)

    T1 = tk.Label(root)
    T1.place(x = 10, y = 540)
    T1.config(text = "Character :", font = ("Courier", 30, "bold"))

    panel4 = tk.Label(root) # Word
    panel4.place(x = 220, y = 595)

    T2 = tk.Label(root)
    T2.place(x = 10,y = 595)
    T2.config(text = "Word :", font = ("Courier", 30, "bold"))

    panel5 = tk.Label(root) # Sentence
    panel5.place(x = 350, y = 645)

    T3 = tk.Label(root)
    T3.place(x = 10, y = 645)
    T3.config(text = "Sentence :",font = ("Courier", 30, "bold"))

    T4 = tk.Label(root)
    T4.place(x = 250, y = 690)
    T4.config(text = "Suggestions :", fg = "red", font = ("Courier", 30, "bold"))

    bt1 = tk.Button(root, command = action1, height = 0, width = 0)
    bt1.place(x = 26, y = 745)

    bt2 = tk.Button(root, command = action2, height = 0, width = 0)
    bt2.place(x = 325, y = 745)

    bt3 = tk.Button(root, command = action3, height = 0, width = 0)
    bt3.place(x = 625, y = 745)

    
    video_loop()
    
    
    print("Starting Application...")
    
    root.mainloop()
    
      
    
def video_loop():
        global vs
        global root
        global panel, panel2,panel3,panel4,panel5
        ok, frame = vs.read()   
        global hs
        global current_symbol
        global bt1, bt2, bt3
        global  current_image, current_image2
        global  str1, word, blank_flag
        

        if ok:
            cv2image = cv2.flip(frame, 1)

            x1 = int(0.5 * frame.shape[1])
            y1 = 10
            x2 = frame.shape[1] - 10
            y2 = int(0.5 * frame.shape[1])

            cv2.rectangle(frame, (x1 - 1, y1 - 1), (x2 + 1, y2 + 1), (255, 0, 0) ,1)
            cv2image = cv2.cvtColor(cv2image, cv2.COLOR_BGR2RGBA)

            current_image = Image.fromarray(cv2image)
            imgtk = ImageTk.PhotoImage(master=root, image = current_image)

            panel.imgtk = imgtk
            panel.config(image = imgtk)
            

            cv2image = cv2image[y1 : y2, x1 : x2]

            gray = cv2.cvtColor(cv2image, cv2.COLOR_BGR2GRAY)

            blur = cv2.GaussianBlur(gray, (5, 5), 2)

            th3 = cv2.adaptiveThreshold(blur, 255 ,cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 11, 2)

            ret, res = cv2.threshold(th3, 70, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
            
            predict(res)

            current_image2 = Image.fromarray(res)

            imgtk = ImageTk.PhotoImage(master=root, image = current_image2)

            panel2.imgtk = imgtk
            panel2.config(image = imgtk)

            panel3.config(text = current_symbol, font = ("Courier", 30))

            panel4.config(text = word, font = ("Courier", 30))

            panel5.config(text = str1,font = ("Courier", 30))

            predicts = hs.suggest(word)
            
            if(len(predicts) > 1):

                bt1.config(text = predicts[0], font = ("Courier", 20))

            else:

                bt1.config(text = "")

            if(len(predicts) > 2):

                bt2.config(text = predicts[1], font = ("Courier", 20))

            else:

                bt2.config(text = "")

            if(len(predicts) > 3):

                bt3.config(text = predicts[2], font = ("Courier", 20))

            else:

                bt3.config(text = "")


        root.after(5, video_loop)

def predict(test_image):
    
        global loaded_model
        
        global loaded_model_dru
        
        global loaded_model_tkdi
        
        global loaded_model_smn
        
        global ct
        
        global current_symbol

        test_image = cv2.resize(test_image, (128, 128))

        result = loaded_model.predict(test_image.reshape(1, 128, 128, 1))


        result_dru = loaded_model_dru.predict(test_image.reshape(1 , 128 , 128 , 1))

        result_tkdi = loaded_model_tkdi.predict(test_image.reshape(1 , 128 , 128 , 1))

        result_smn = loaded_model_smn.predict(test_image.reshape(1 , 128 , 128 , 1))

        prediction = {}

        prediction['blank'] = result[0][0]

        inde = 1
        
        global word, str1, blank_flag
        
        
        for i in ascii_uppercase:

            prediction[i] = result[0][inde]

            inde += 1

        #LAYER 1

        prediction = sorted(prediction.items(), key = operator.itemgetter(1), reverse = True)

        current_symbol = prediction[0][0]


        #LAYER 2

        if(current_symbol == 'D' or current_symbol == 'R' or current_symbol == 'U'):

        	prediction = {}

        	prediction['D'] = result_dru[0][0]
        	prediction['R'] = result_dru[0][1]
        	prediction['U'] = result_dru[0][2]

        	prediction = sorted(prediction.items(), key = operator.itemgetter(1), reverse = True)

        	current_symbol = prediction[0][0]

        if(current_symbol == 'D' or current_symbol == 'I' or current_symbol == 'K' or current_symbol == 'T'):

        	prediction = {}

        	prediction['D'] = result_tkdi[0][0]
        	prediction['I'] = result_tkdi[0][1]
        	prediction['K'] = result_tkdi[0][2]
        	prediction['T'] = result_tkdi[0][3]

        	prediction = sorted(prediction.items(), key = operator.itemgetter(1), reverse = True)

        	current_symbol = prediction[0][0]

        if(current_symbol == 'M' or current_symbol == 'N' or current_symbol == 'S'):

        	prediction1 = {}

        	prediction1['M'] = result_smn[0][0]
        	prediction1['N'] = result_smn[0][1]
        	prediction1['S'] = result_smn[0][2]

        	prediction1 = sorted(prediction1.items(), key = operator.itemgetter(1), reverse = True)

        	if(prediction1[0][0] == 'S'):

        		current_symbol = prediction1[0][0]

        	else:

        		current_symbol = prediction[0][0]
        
        if(current_symbol == 'blank'):

            for i in ascii_uppercase:
                ct[i] = 0

        ct[current_symbol] += 1

        if(ct[current_symbol] > 60):

            for i in ascii_uppercase:
                if i == current_symbol:
                    continue

                tmp = ct[current_symbol] - ct[i]

                if tmp < 0:
                    tmp *= -1

                if tmp <= 20:
                    ct['blank'] = 0

                    for i in ascii_uppercase:
                        ct[i] = 0
                    return

            ct['blank'] = 0

            for i in ascii_uppercase:
                ct[i] = 0

            if current_symbol == 'blank':

                if blank_flag == 0:
                    blank_flag = 1

                    if len(str1) > 0:
                        str1 += " "

                    str1 += word

                    word = ""

            else:

                if(len(str1) > 16):
                    str1 = ""

                blank_flag = 0

                word += current_symbol

def action1():
        
        global word, str1, hs
        predicts = hs.suggest(word)
        if(len(predicts) > 0):

            word = ""

            str1 += " "

            str1 += predicts[0]

def action2():
        global word, str1
        predicts = hs.suggest(word)
        if(len(predicts) > 1):
            word = ""
            str1 += " "
            str1 += predicts[1]

def action3():
        global word, str1
        predicts = hs.suggest(word)
        if(len(predicts) > 2):
            word = ""
            str1 += " "
            str1 += predicts[2]

def action4():
        global word, str1
        predicts = hs.suggest(word)
        if(len(predicts) > 3):
            word = ""
            str1 += " "
            str1 += predicts[3]

def action5():
        global word, str1
        predicts = hs.suggest(word)
        if(len(predicts) > 4):
            word = ""
            str1 += " "
            str1 += predicts[4]
            
def destructor():
    
        global vs, root

        print("Closing Application...")

        root.destroy()
        vs.release()
        cv2.destroyAllWindows()
        
    
        
  
   
def WriteonAir():
    strt()
    
def recognize_speech():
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
def text_to_sign_language(text):
    output_frames = []

    for word in text.split():
        for letter in word:
            letter_image_path = f"C:\\signs/{letter.upper()}.png"
            if os.path.exists(letter_image_path):
                image2 = cv2.imread(letter_image_path)
                output_frames.append(image2)
            else:
                return None

        # Adding a pause of 3 seconds for each space
        output_frames.append(None)  # Adding None for space

    return output_frames

def run_feature(feature_name):
    if feature_name == "Audio to Sign":
        text = recognize_speech()
        if text is None:
            print("Sorry! This system did not understand your input.")
            text = "NONE"
            
        
        frames = text_to_sign_language(text)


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

def AudioTosign():
    run_feature("Audio to Sign")

wine()

Button(win, text='SignToText',padx=95,bg='#199ef3',fg='white',relief=RAISED ,width=1,bd=5,font=('Helvatica',12,'bold'),command=stotext)\
      .place(x=width-250,y=400)
Button(win, text='WriteOnAir',padx=95,bg='#199ef3',fg='white',relief=RAISED,width=1,bd=5,font=('Helvatica',12,'bold') ,command= WriteonAir)\
      .place(x=width-250,y=450)
Button(win,text='AudioToSign',padx=95,bg='#199ef3',fg='white',relief=RAISED,width=1,bd=5,font=('Helvatica',12,'bold') ,command=AudioTosign)\
      .place(x=width-250,y=500)
#Button(win,text='Change Vid',padx=95,bg='#199ef3',fg='white',relief=RAISED ,width=1,bd=5,font=('Helvatica',12,'bold'),command=video)\
#      .place(x=width-250,y=550)
Button(win,text='Exit',padx=95,bg='#199ef3',fg='white',relief=RAISED,width=1,bd=5,font=('Helvatica',12,'bold') ,command=win.destroy)\
      .place(x=width-250,y=600)

win.mainloop()