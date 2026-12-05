label HonokaGallery:
stop channel3
play channel3 "images/sounds/asianmusic02.mp3"
scene honokabackground
show honokamaingallery at gallerypos01 with moveinleft
call screen galleryhonoka()
screen galleryhonoka():
    text "{font=Gui/Heroes Legend.ttf}Naughty Honoka{/font}" color "#FF0000" size 50 outlines [(3, "#fff4", 0, 0), (3, "#fff8", 0, 0),  (2, "#fffc", 0, 0)] at gallerytoptext02
    add "icons/returnicon.png"
    button:
        focus_mask True
        button:
            xpos 1730
            ypos 1020
            xysize(145, 40)
            action [Hide ("gallerysawyer"), Jump ("MainGallery03b")]
    add "gallery/animidle.png" xpos 35 ypos 1010
    text "{font=Gui/Heroes Legend.ttf}Animation{/font}" color "#FF0000" size 25 outlines [(2, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at galleryanimpos
    button:
            xpos 35
            ypos 1010
            xysize(300, 60)
            action [Hide ("galleryhonoka"), Jump ("HonokaGalleryAnim")]
    
    if renpy.seen_image("honokafuckcum01") or persistent.galUnlock:
        imagebutton:
            focus_mask True
            idle "gallery/honokagallery01.png" xpos 400 ypos 100
            hover "gallery/honokagallery01.png"
            action [Hide ("galleryhonoka"), Jump ("HonokaGallery01")]
    text "{font=Gui/Heroes Legend.ttf}Office Sex{/font}" color "#FF0000" size 20 outlines [(2, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at gallerytext01
    if renpy.seen_image("honokafuckcum01") == False and persistent.galUnlock == False:
        imagebutton:
            focus_mask True
            idle "gallery/gallerylocked.png" xpos 400 ypos 100
            hover "gallery/gallerylocked.png"
            action Jump ("HonokaGallery")

label HonokaGalleryAnim:
call screen screenanimhonoka()
screen screenanimhonoka():
    modal True
    add "gallery/honokabackground.jpg"
    add "icons/backicon.png" at posbackicon
    if animcount == 1:
        add "honokaanimcos" xalign -0.1 yalign 1.0
    if animcount == 2:
        add "honokaanimnak" xalign -0.1 yalign 1.0
    button:
        xpos 1730
        ypos 1020
        xysize(120, 50)        
        action [renpy.hide_screen("screenanimhonoka"), SetVariable ("animcount", 1), Jump ("HonokaGallery")]
    text "{font=Gui/Heroes Legend.ttf}      Honoka{/font}" color "#FF0000" size 50 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosHero03
    text "{font=Gui/Heroes Legend.ttf}Age: 18{/font}" color "#FF0000" size 22 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosAge01
    text "{font=Gui/Heroes Legend.ttf}Height: 5ft2{/font}" color "#FF0000" size 25 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosHeight01
    text "{font=Gui/Heroes Legend.ttf}36FF-24-36{/font}" color "#FF0000" size 25 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosMeasurements
    text "{font=Gui/Heroes Legend.ttf}Sexual Kinks{/font}" color "#FF0000" size 30 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosKink
    text "{font=Gui/Heroes Legend.ttf}Male Domination{/font}" color "#FF0000" size 30 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosKink01
    text "{font=Gui/Heroes Legend.ttf}Titfucking/Paizuri{/font}" color "#FF0000" size 30 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosKink02
    add "gallery/honokaanim01.png" xpos 1100 ypos 800
    button:
        xpos 1100
        ypos 800
        xysize(100, 100)        
        action [SetVariable ("animcount", 1), Show ("screenanimhonoka")]
    add "gallery/honokaanim02.png" xpos 1220 ypos 800
    button:
        xpos 1220
        ypos 800
        xysize(100, 100)        
        action [SetVariable ("animcount", 2), Show ("screenanimhonoka")]

label HonokaGallery01:
$ renpy.call_replay("HonokaSexAgain")
stop music
stop channel2
stop channel1
stop channel3
jump HonokaGallery