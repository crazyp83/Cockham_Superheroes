label MeraGallery:
stop channel3
play channel3 "images/v08/oceanunderwater.mp3"
scene merabackground
show meramaingallery at gallerypos01 with moveinleft
call screen gallerymera()
screen gallerymera():
    add "icons/returnicon.png"
    text "{font=Gui/Heroes Legend.ttf}Naughty Queen Mera{/font}" color "#FF0000" size 50 outlines [(3, "#fff4", 0, 0), (3, "#fff8", 0, 0),  (2, "#fffc", 0, 0)] at gallerytoptext02
    button:
        focus_mask True
        button:
            xpos 1730
            ypos 1020
            xysize(145, 40)
            action [Hide ("gallerymera"), Jump ("MainGallery06")]
    add "gallery/animidle.png" xpos 35 ypos 1010
    text "{font=Gui/Heroes Legend.ttf}Animation{/font}" color "#FF0000" size 25 outlines [(2, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at galleryanimpos
    button:
            xpos 35
            ypos 1010
            xysize(300, 60)
            action [Hide ("gallerymera"), Jump ("MeraGalleryAnim")]
    
    if renpy.seen_image("laraocean35") or persistent.galUnlock:
        imagebutton:
            focus_mask True
            idle "v08/meragallery01.png" xpos 400 ypos 100
            hover "v08/meragallery01.png"
            action [Hide ("gallerymera"), Jump ("MeraGallery01")]
    text "{font=Gui/Heroes Legend.ttf}Water Breeding{/font}" color "#871F78" size 20 outlines [(2, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at gallerytext01
    if renpy.seen_image("laraocean35") == False and persistent.galUnlock == False:
        imagebutton:
            focus_mask True
            idle "gallery/gallerylocked.png" xpos 400 ypos 100
            hover "gallery/gallerylocked.png"
            action Jump ("MeraGallery")

label MeraGalleryAnim:
stop sound
stop channel3
play channel3 "images/sounds/sexy14.mp3"
call screen screenanimmera()
screen screenanimmera():
    modal True
    add "gallery/merabackground.jpg"
    add "icons/backicon.png" at posbackicon
    if animcount == 1:
        add "meraanimcos" xalign -0.1 yalign 1.0
    if animcount == 2:
        add "meraanimnak" xalign -0.1 yalign 1.0
    button:
        xpos 1730
        ypos 1020
        xysize(120, 50)        
        action [renpy.hide_screen("screenanimmera"), SetVariable ("animcount", 1), Jump ("MeraGallery")]
    text "{font=Gui/Heroes Legend.ttf}Queen Mera{/font}" color "#FF0000" size 50 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosHero02
    text "{font=Gui/Heroes Legend.ttf}Age: 36{/font}" color "#FF0000" size 22 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosAge01
    text "{font=Gui/Heroes Legend.ttf}Height: 5ft10{/font}" color "#FF0000" size 25 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosHeight01
    text "{font=Gui/Heroes Legend.ttf}38DDD-24-40{/font}" color "#FF0000" size 25 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosMeasurements
    text "{font=Gui/Heroes Legend.ttf}Sexual Kinks{/font}" color "#FF0000" size 30 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosKink
    text "{font=Gui/Heroes Legend.ttf}Male Domination{/font}" color "#FF0000" size 30 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosKink01
    text "{font=Gui/Heroes Legend.ttf}Water Sports{/font}" color "#FF0000" size 30 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosKink02
    text "{font=Gui/Heroes Legend.ttf}Anal{/font}" color "#FF0000" size 30 outlines [(3, "#fff4", 0, 0), (2, "#fff8", 0, 0),  (1, "#fffc", 0, 0)] at PosKink03
    add "gallery/meraanim01.png" xpos 1100 ypos 800
    button:
        xpos 1100
        ypos 800
        xysize(100, 100)        
        action [SetVariable ("animcount", 1), Show ("screenanimmera")]
    add "gallery/meraanim02.png" xpos 1220 ypos 800
    button:
        xpos 1220
        ypos 800
        xysize(100, 100)        
        action [SetVariable ("animcount", 2), Show ("screenanimmera")]

label MeraGallery01:
$ renpy.call_replay("MeraSex")
stop music
stop channel2
stop channel1
stop channel3
jump MeraGallery
