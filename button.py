import main

class button:
    global media
    global override
    def __init__(self,m,ovr): # m = file , ovr = boolean
        media = m
        override = ovr

    def setMedia(self,m):
        media = m

    def setOvr(self,ovr):
        override = ovr
    
    def getMedia(self):
        return self.media
    
    def getOvr(self):
        return self.ovr
    
    def play(self):
        if override: #if the song can play over things or it cant but there is no song playing then it can play (elsewise it doesn't)
            main.playMusic(self.media)
            main.playing(True) #sets it try that override song is playing