import os
import sys
import tkinter

root = tkinter.Tk()
root.title("novaTop Content")

def novaTopFlex():
	os.system("xdg-open https://novatopflex.wordpress.com/category/novatopflex")

def geoTopFlex():
	os.system("xdg-open https://novatopflex.wordpress.com/category/geotopflex")

def futoTopFlex():
	os.system("xdg-open https://novatopflex.wordpress.com/category/futotopflex")

def novaTopFlex2():
	os.system("xdg-open https://www.youtube.com/@novaTopFlex")

def novaTopFlex3():
	os.system("xdg-open https://www.github.com/novaTopFlex")

def novaTopFlex4():
	os.system("xdg-open https://mastodon.social/@novaTopFlex")

def novaTopFlex5():
	os.system("xdg-open https://infosec.exchange/@novaTopFlex")

def novaTopFlex6():
	os.system("xdg-open https://linux.social/@novaTopFlex")

def geoTopFlex2():
	os.system("xdg-open https://www.youtube.com/@geoTopFlex")

def geoTopFlex3():
	os.system("xdg-open https://mapstodon.space/@geoTopFlex")

def futoTopFlex2():
	os.system("xdg-open https://www.youtube.com/@futoTopFlex")

def hypeTopFlex():
	os.system("xdg-open https://novatopflex.wordpress.com/category/hype-for-the-future")

ntf = tkinter.Button(root,text="novaTopFlex on WordPress",command=novaTopFlex)
ntf2 = tkinter.Button(root,text="novaTopFlex on YouTube",command=novaTopFlex2)
ntf3 = tkinter.Button(root,text="novaTopFlex on GitHub",command=novaTopFlex3)
ntf4 = tkinter.Button(root,text="novaTopFlex on Mastodon",command=novaTopFlex4)
ntf5 = tkinter.Button(root,text="novaTopFlex on Mastodon (InfoSec)",command=novaTopFlex5)
ntf6 = tkinter.Button(root,text="novaTopFlex on Mastodon (Linux)",command=novaTopFlex6)
gtf = tkinter.Button(root,text="geoTopFlex on WordPress",command=geoTopFlex)
gtf2 = tkinter.Button(root,text="geoTopFlex on YouTube",command=geoTopFlex2)
gtf3 = tkinter.Button(root,text="geoTopFlex on Mastodon",command=geoTopFlex3)
ftf = tkinter.Button(root,text="futoTopFlex on WordPress",command=futoTopFlex)
ftf2 = tkinter.Button(root,text="futoTopFlex on YouTube",command=futoTopFlex2)
htf = tkinter.Button(root,text="Hype for the Future",command=hypeTopFlex)

ntf.pack()
ntf2.pack()
ntf3.pack()
ntf4.pack()
ntf5.pack()
ntf6.pack()
gtf.pack()
gtf2.pack()
gtf3.pack()
ftf.pack()
ftf2.pack()
htf.pack()

root.mainloop()
