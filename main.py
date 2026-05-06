import presets
import keyboard
from pygame import mixer
import pygame

button1Bind = [["ctrl"],["shift"],["1"]]
button2Bind = [["ctrl"],["shift"],["2"]]
button3Bind = [["ctrl"],["shift"],["3"]]
button4Bind = [["ctrl"],["shift"],["4"]]
button5Bind = [["ctrl"],["shift"],["5"]]
button6Bind = [["ctrl"],["shift"],["6"]]

states = []
currentState = None
playing = False

mainMixer = mixer.init()

def playSound():
    mixer.init()

def stopMusic():
    mixer.stop()

def playOverride(media):
    mixer.load(media)
    mixer.play()

def newBPreset(mp3,num):
    states.append(presets())

def updateSongState(state): 
    playing = state



while True:
    # if keyboard.is_pressed(button1Bind[0]) and keyboard.is_pressed(button1Bind[1]) and keyboard.is_pressed(button1Bind[2]):
    #     states[currentState].playButton(1)
    # if keyboard.is_pressed(button1Bind[0]) and keyboard.is_pressed(button1Bind[1]) and keyboard.is_pressed(button1Bind[2]):
    #     states[currentState].playButton(2)
    # if keyboard.is_pressed(button1Bind[0]) and keyboard.is_pressed(button1Bind[1]) and keyboard.is_pressed(button1Bind[2]):
    #     states[currentState].playButton(3)
    # if keyboard.is_pressed(button1Bind[0]) and keyboard.is_pressed(button1Bind[1]) and keyboard.is_pressed(button1Bind[2]):
    #     states[currentState].playButton(4)
    if states != []:
        for i in states[currentState].buttons:
            if keyboard.is_pressed("Control_L") and keyboard.is_pressed("y") and keyboard.is_pressed(i):
                # states[currentState].playButton(i)
                print("poop", i)