# -*- coding: utf-8 -*-
"""
Created on Tue Feb 10 23:01:07 2026

@author: Namozov Farrux
"""
malumotlar_bazasi= {'ai nima':'suniy intelekt','2*2=?':'4','shorchi':'termizdagi 1ta joy',
'termiz qanday joy':'surxondaryodagi ajoyib joy','elon musk kim':'dunyodagi eng boy odam',
'pythonda ishlisanmi?':'ha'}
Game=input("ismingiz nima profile uchun:")
if Game=="Farrux":
    print("salom!")
    savol=input("savol bering:").lower()
    sozlar=savol.split()
    topildi=False
    for kalit in malumotlar_bazasi:
        if savol in kalit:
            print(malumotlar_bazasi[kalit])
        topildi=True
        break
    if not topildi:
            if savol=="men kimman?":
                print(Game)
            else:
                print("....")

elif Game=="Gemini":
  print("salom Gemini AI")
  savol=input("savol bering:").lower()
  sozlar=savol.split()
  topildi=False
  for kalit in malumotlar_bazasi:
      if savol in kalit:
          print(malumotlar_bazasi[kalit])
          topildi=True
          break
elif Game=="Behruz":
 print("hayr Behruz!")
elif Game=="Chatbot":
   print("C:/Users/Namozov Farrux/Desktop/Termez_Cyberpunk.pptx")
   savol=input("savol bering:").lower()
   sozlar=savol.split()
   topildi=False
   for kalit in malumotlar_bazasi:
       if kalit in savol:
           print(malumotlar_bazasi[kalit])
           topildi=True
           break