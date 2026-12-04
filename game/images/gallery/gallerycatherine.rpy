label CatherineGallery:
stop channel3
play channel3 "images/sounds/gala.mp3"
scene catherinebackground
show catherinemaingallery at gallerypos01 with moveinleft
call screen gallerycatherine()
screen gallerycatherine():
    add "icons/returnicon.png"
    text "{font=Gui/Heroes Legend.ttf}Naughty Catherine Krass{/font}" color "#FF0000" size 50 outlines [(3, "#fff4", 0, 0), (3, "#fff8", 0, 0),  (2, "#fffc", 0, 0)] at gallerytoptext02
    button:
        focus_mask True
        button:
            xpos 1730
            ypos 1020
            xysize(145, 40)
            action [Hide ("gallerycatherine"), Jump ("MainGallery03")]
    add "gallery/animidle.png" xpos 35 ypos 1010
    text "{font=Gui/Heroes Legend.ttf}Animation{/font}" color "#FF0000" size 25 outlines [(2, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at galleryanimpos
    button:
            xpos 35
            ypos 1010
            xysize(300, 60)
            action [Hide ("gallerycatherine"), Jump ("CatherineGalleryAnim")]
     
    if renpy.seen_image("catherineshowercum04") or persistent.galUnlock:
        imagebutton:
            focus_mask True
            idle "gallery/catherinegallery01.png" xpos 400 ypos 100
            hover "gallery/catherinegallery01.png"
            action [Hide ("gallerycatherine"), Jump ("CatherineGallery01")]
    text "{font=Gui/Heroes Legend.ttf}Shower Sex{/font}" color "#FF0000" size 20 outlines [(2, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at gallerytext01
    if renpy.seen_image("catherineshowercum04") == False and persistent.galUnlock == False:
        imagebutton:
            focus_mask True
            idle "gallery/gallerylocked.png" xpos 400 ypos 100
            hover "gallery/gallerylocked.png"
            action Jump ("CatherineGallery")

label CatherineGalleryAnim:
stop channel3
play channel3 "images/sounds/sexy09.mp3"
call screen screenanimcatherine()
screen screenanimcatherine():
    modal True
    add "gallery/catherinebackground.jpg"
    add "icons/backicon.png" at posbackicon
    if animcount == 1:
        add "cathanimlin" xalign -0.1 yalign 1.0
    if animcount == 2:
        add "cathanimnak" xalign -0.1 yalign 1.0
    button:
        xpos 1730
        ypos 1020
        xysize(120, 50)        
        action [renpy.hide_screen("screenanimcatherine"), SetVariable ("animcount", 1), Jump ("CatherineGallery")]
    text "{font=Gui/Heroes Legend.ttf}      Catherine Krass{/font}" color "#FF0000" size 50 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosHero01
    text "{font=Gui/Heroes Legend.ttf}Age: 26{/font}" color "#FF0000" size 22 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosAge01
    text "{font=Gui/Heroes Legend.ttf}Height: 5ft9{/font}" color "#FF0000" size 25 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosHeight01
    text "{font=Gui/Heroes Legend.ttf}34D-22-38{/font}" color "#FF0000" size 25 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosMeasurements
    text "{font=Gui/Heroes Legend.ttf}Sexual Kinks{/font}" color "#FF0000" size 30 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosKink
    text "{font=Gui/Heroes Legend.ttf}Muscle Sex{/font}" color "#FF0000" size 30 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosKink01
    text "{font=Gui/Heroes Legend.ttf}Orgies{/font}" color "#FF0000" size 30 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosKink02
    text "{font=Gui/Heroes Legend.ttf}Lesbian{/font}" color "#FF0000" size 30 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosKink03
    add "gallery/cathanim01.png" xpos 1100 ypos 800
    button:
        xpos 1100
        ypos 800
        xysize(100, 100)        
        action [SetVariable ("animcount", 1), Show ("screenanimcatherine")]
    add "gallery/cathanim02.png" xpos 1220 ypos 800
    button:
        xpos 1220
        ypos 800
        xysize(100, 100)        
        action [SetVariable ("animcount", 2), Show ("screenanimcatherine")]

label CatherineGallery01:
$ renpy.call_replay("CatherineFuckScene")
stop music
stop channel2
stop channel1
stop channel3
jump CatherineGallery