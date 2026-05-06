import button 


class presets:

    global buttons
    
    def __init__(self,num=6):
        buttons = [""]*num

    def addButton(self,num):
        buttons.append("")
    
    def setButton(self,media,num,ovr):
            buttons.insert(button(media,ovr),num-1)

    def playButton(self,num):
            stopOther(buttons[num-1].play(),1)

    def stopOther(stop,num):
        if stop:
            for i in buttons:
                if i == num:
                    continue
                else:
                    buttons[i].stop()

    
