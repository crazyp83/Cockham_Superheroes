label ThreesomeLevelThree:
play music "images/sounds/sexy14.mp3" volume 0.5
scene level03sex01 with fade
cm "You're carrying me around like a sack of potatoes..."
mc "It's just the most efficient way of carrying you to go as fast as possible!"
scene level03sex03 with dissolve
cm "But it's so rough... Shouldn't we be waiting for Lara anyway?"
mc "I am your Harem Master, and I'm horny I told you! Forget about Lara, she'll get here when she gets here!"
play sound "images/sounds/moan03.mp3"
scene level03sex06 with dissolve
cm "Then you'd better hurry and remove my top before she arrives..."
scene level03sex07 with dissolve
mc "Fuck yeah... I can never get enough of these giant funbags of yours Carol!"
scene level03sex09 with dissolve
lc "I see I've arrived just at the right moment..."
scene level03sex10:
    subpixel True
    xoffset 0 yoffset -1400 
    linear 8.0 xoffset -50 yoffset -100
with dissolve
$ renpy.pause(3.0, hard='True')
mc "That's right, I was just about to slap my enormous battering ram on Captain MILF's giant tiddies..."
lc "Well, let me get closer to the action then..."
scene level03sex12:    
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
lc "You can start, I'm looking."
cm "I prefer not to look so I can Super-Sense when his heavy rod is about to hit my sensitive nipples..."
scene level03sex13 with dissolve
mc "Interesting... So I won't tell you when I'm about to..."
scene level03sex14 with dissolve
play sound "images/sounds/thud.mp3"
mc "...SLAP YOU with it Carol!"
scene level03sex13 with dissolve
cm "OOoh, I can feel every vein of your colossal Super-Cock [name] when you do it!"
lc "Then keep going, keep SLAPPING her tits with it!"
window hide
play channel1 [ "images/sounds/thud.mp3", "<silence .8>"]
scene milflevelslap
pause
stop channel1

scene level03sex15 with dissolve
play sound "images/sounds/moan02.mp3"
cm "Oooh, I think you might even have bruised my titflesh, that billy club of yours is just so HEAVY and POWERFUL!"
scene level03sex16:    
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
cm "It's absolutely ROCK-HARD despite its monstrous size. Only my legs muscles are STRONG enough to tame such a beast..."
scene level03sex17 with dissolve
lc "Great idea Carol, I'll get out of this bra and panties, cos I want to SEE THAT!"
scene level03sex18:
    subpixel True
    xoffset 0 yoffset 0
    linear 8.0 xoffset -50 yoffset -1400
with dissolve
$ renpy.pause(3.0, hard='True')
lc "I'm going to make myself nice and wet for later on..."
mc "You'd better be cos my cock is a full twenty inches ROCK-HARD these days!"
cm "Oh God, so big ssoo so big..."
scene milflevelfootscenestart with dissolve
lc "You can do it Carol, make that donkey-dick come all over the place, let's see how much spunk he has in his level 3 cum factories!"                                                                                                                            
play channel1 "images/sounds/wank.mp3"
play channel2 "images/sounds/boymoan04.mp3"

label MilfLevelFootSlowNew:
$ milflevelfootfastnew = False
hide slower
hide faster
hide nexticon
hide assview
hide pov
scene milflevelfootsceneslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show faster:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
call screen milflevelfootslownew()
screen milflevelfootslownew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("MilfLevelFootFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("MilfLevelFootPOVSlowNew")

label MilfLevelFootFastNew:
hide slower
hide faster
hide nexticon
hide assview
hide pov
if milflevelfootfastnew == False:
    mc "I need to ram my dong between those hot thighs FASTER now!"
    $ milflevelfootfastnew = True
scene milflevelfootscenefastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show nexticon:
    xpos 1750 ypos 1020
show pov:
    xpos 1700 ypos 500
call screen milflevelfootfastnew()
screen milflevelfootfastnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("MilfLevelFootSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("MilfLevelFootPOVFastNew")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("MilfLevelFootEndNew")

label MilfLevelFootPOVSlowNew:
$ milflevelfootfastnew = False
hide slower
hide faster
hide nexticon
hide assview
hide pov
scene milflevelfootpovslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
call screen milflevelfootslowpovnew()
screen milflevelfootslowpovnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("MilfLevelFootPOVFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("MilfLevelFootSlowNew")

label MilfLevelFootPOVFastNew:
hide slower
hide faster
hide nexticon
hide assview
hide pov
if milflevelfootfastnew == False:
    mc "I need to ram my dong between those hot thighs FASTER now!"
    $ milflevelfootfastnew = True
scene milflevelfootpovfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show nexticon:
    xpos 1750 ypos 1020
show assview:
    xpos 1700 ypos 500
call screen milflevelfootfastpovnew()
screen milflevelfootfastpovnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("MilfLevelFootPOVSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("MilfLevelFootFastNew")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("MilfLevelFootEndNew")

label MilfLevelFootEndNew:
hide nexticon
hide pov
hide assview
hide faster
hide slower
scene milflevelfootcum01 with dissolve
stop channel1
mc "Oh God!"
cm "You're spurting little globs of cum already aren't you naughty boy?"
scene milflevelfootcum02:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve    
lc "He's clearly not going to be able to hold off much longer..."
scene milflevelfootcum03 with dissolve
stop channel2
play sound "images/sounds/boymoan05.mp3" volume 0.75
mc "AAAH!"
window hide
with fastflash
play channel1 "images/v031/boyorgasm02.mp3" volume 0.5
lc "Dear Lord, that's a MASSIVE cumshot!"
scene milflevelfootcum04 with dissolve
play sound "images/sounds/splooge01.mp3"
lc "And they keep coming fast and FURIOUS!"
window hide
with hpunch
mc "I'm not done yet, RHAAA!!!"
scene milflevelfootcum05:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve  
play sound "images/sounds/moan04.ogg"
cm "You're drenching me with your thick potent scum! AAAH, I'm cumming too!"
window hide
with fastflash
play sound "images/sounds/moan05.mp3" volume 0.5
mc "Yes, cum with me Carol, AAAAH!"
window hide
with vpunch
cm "OOOH!"
scene milflevelfootcum06 with dissolve
stop channel1
play sound "images/sounds/panting.mp3"
cm "You came a truly level three Super-Load!"
mc "Uuuh..."
scene milflevelfootcum07:
    subpixel True
    xpos 0.0
    linear 6.0 xpos -0.1
with dissolve
lc "Are you out of steam already [name]?"
mc "Don't count on it! I'll be ready to go again in NO TIME!"
cm "Well I'll be going to clean myself in the jacuzzi sweetie pie."
scene milflevelbath01:
    subpixel True
    xoffset 0 yoffset 0
    linear 8.0 xoffset -50 yoffset -1400
with dissolve
$ renpy.pause(3.0, hard='True')
cm "Don't mind me! I'll join you later."
scene laralevel01:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
mc "Scoot over here Lara, I want to titfuck those big tits of yours! Cos that's something I haven't done yet apparently."
scene laralevel02 with dissolve
play sound "images/sounds/lick01.ogg"
if age >= 20:
    lc "First I need to clean that monster schlong of all the filthy dregs of cum still covering it..."
if age == 18 or age == 19:
    lc "First I need to clean that teenage monster schlong of all the filthy dregs of cum still covering it..."
scene laralevel03 with dissolve
play sound "images/sounds/lick02.mp3"
mc "Yeah, that's a good girl..."
scene laralevel04 with dissolve
stop sound
lc "You want a titfuck hey?"
scene milflevelbath02 with dissolve
cm "Oh yeah, that's good idea, I know how much [name] just LOVES titfucks."
scene laratitfuckscenestart with dissolve
lc "Right here between my big fat tits?"
play sound "images/sounds/boymoan.mp3" volume 0.75
mc "Ohhhh..."
play channel1 "images/sounds/wank.mp3"
play channel2 "images/sounds/boymoan04.mp3"

label LaraTitfuckSlowNew:
$ laratitfuckfastnew = False
hide slower
hide faster
hide nexticon
hide assview
hide pov
scene laratitfucksceneslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show faster:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
call screen laratitfuckslownew()
screen laratitfuckslownew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LaraTitfuckFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LaraTitfuckPOVSlowNew")

label LaraTitfuckFastNew:
hide slower
hide faster
hide nexticon
hide assview
hide pov
if laratitfuckfastnew == False:
    lc "You want me to go faster [name]? You want to slide that MONSTERCOCK of yours even more POWERFULLY between my mounds?"
    $ laratitfuckfastnew = True
scene laratitfuckscenefastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show nexticon:
    xpos 1750 ypos 1020
show pov:
    xpos 1700 ypos 500
call screen laratitfuckfastnew()
screen laratitfuckfastnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LaraTitfuckSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LaraTitfuckPOVFastNew")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LaraTitfuckEndNew")

label LaraTitfuckPOVSlowNew:
$ laratitfuckfastnew = False
hide slower
hide faster
hide nexticon
hide assview
hide pov
scene laratitfuckpovslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
call screen laratitfuckslowpovnew()
screen laratitfuckslowpovnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LaraTitfuckPOVFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LaraTitfuckSlowNew")

label LaraTitfuckPOVFastNew:
hide slower
hide faster
hide nexticon
hide assview
hide pov
if laratitfuckfastnew == False:
    lc "You want me to go faster [name]? You want to slide that MONSTERCOCK of yours even more POWERFULLY between my mounds?"
    $ laratitfuckfastnew = True
scene laratitfuckpovfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show nexticon:
    xpos 1750 ypos 1020
show assview:
    xpos 1700 ypos 500
call screen laratitfuckfastpovnew()
screen laratitfuckfastpovnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LaraTitfuckPOVSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LaraTitfuckFastNew")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LaraTitfuckEndNew")

label LaraTitfuckEndNew:
hide nexticon
hide pov
hide assview
hide faster
hide slower
stop channel1
scene laralevel05 with dissolve
cm "I'm back! How is he going?"
mc "Gggg...."
stop channel1
stop channel2
play sound "images/sounds/panting.mp3"
lc "He's on the edge. But I maintained him there... Just to tease him."
cm "Then he needs a DOUBLE TITFUCK to make him EXPLODE!"
scene laralevel06:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
lc "We'll take him from both ends!"
scene leveldoubletitpovstart with fastdissolve
cm "You're going to get four big tits wrapped around your huge Super-Hero dong."
mc "Oh God, I can't wait!"
play channel1 "images/sounds/wetmassage.mp3"
play channel2 "images/sounds/boymoan02.mp3"

label LevelDoubleTitSlowNew:
$ leveldoubletitfastnew = False
hide slower
hide faster
hide nexticon
hide backicon
hide pov
scene leveldoubletitbackslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show faster:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
call screen leveldoubletitslownew()
screen leveldoubletitslownew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelDoubleTitFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelDoubleTitPOVSlowNew")

label LevelDoubleTitFastNew:
hide slower
hide faster
hide nexticon
hide backicon
hide pov
if leveldoubletitfastnew == False:
    cm "I think he wants us to rub our big breasts against his huge pole even faster..."
    $ leveldoubletitfastnew = True
scene leveldoubletitbackfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show nexticon:
    xpos 1750 ypos 1020
show pov:
    xpos 1700 ypos 500
call screen leveldoubletitfastnew()
screen leveldoubletitfastnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelDoubleTitSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelDoubleTitPOVFastNew")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelDoubleTitEndNew")

label LevelDoubleTitPOVSlowNew:
$ leveldoubletitfastnew = False
hide slower
hide faster
hide nexticon
hide backicon
hide pov
scene leveldoubletitpovslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show faster:
    xpos 50 ypos 500
show backicon:
    xpos 1700 ypos 500
call screen leveldoubletitslowpovnew()
screen leveldoubletitslowpovnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelDoubleTitPOVFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelDoubleTitSlowNew")

label LevelDoubleTitPOVFastNew:
hide slower
hide faster
hide nexticon
hide backicon
hide pov
if leveldoubletitfastnew == False:
    cm "I think he wants us to rub our big breasts against his huge pole even faster..."
    $ leveldoubletitfastnew = True
scene leveldoubletitpovfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show nexticon:
    xpos 1750 ypos 1020
show backicon:
    xpos 1700 ypos 500
call screen leveldoubletitfastpovnew()
screen leveldoubletitfastpovnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelDoubleTitPOVSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelDoubleTitFastNew")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelDoubleTitEndNew")

label LevelDoubleTitEndNew:
hide nexticon
hide pov
hide assview
hide faster
hide slower
stop channel1
mc "All that titflesh against my shaft... Uuuh..."
scene leveldoubletitcum01:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
lc "...is making you want to come?"
cm  "I can see a plume of pre-spunk already pissing out of his cumslit..."
scene leveldoubletitcum02 with dissolve
stop channel1
stop channel2
play channel1 "images/sounds/boyorgasm01.mp3" volume 0.75
play sound "images/sounds/splooge01.mp3" volume 0.75
lc "There you go!"
window hide
with fastflash
mc "AAAH!!!"
scene leveldoubletitcum03:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/wow.mp3" volume 0.75
cm "Wow, he's cumming even MORE than before!"
window hide 
with hpunch
play sound "images/sounds/splooge01.mp3" volume 0.75
lc "And more POWERFULLY!"
scene leveldoubletitcum04:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/moan03.mp3" volume 0.75
cm "There is no stopping the DELUGE of cum!"
window hide
with fastflash
lc "I have an idea..."
scene leveldoubletitcum05 with dissolve
play sound "images/sounds/blow01.mp3"
mc "OHHH! UUUH!!!"
window hide
with vpunch
cm "Mmmh, yes, now he's cumming directly down your throat Lara!"
scene leveldoubletitcum06:
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/blow02.mp3"
lc "Gggbbb..."
window hide
with fastflash
cm "Sweet Lord, you're really sucking him DRY!"
scene leveldoubletitcum07 with dissolve
play sound "images/v08/blowend.mp3"
lc "Can't...take it...anymore..."
scene leveldoubletitcum08 with dissolve
stop channel1
play sound "images/sounds/lick02.mp3"
cm "He finally stopped EXPLODING. How was it sweetie?"
scene leveldoubletitcum09:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/panting.mp3"
mc "Oh God, oh God..."
scene leveldoubletitcum10:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/lick01.ogg"
cm "We're going to clean that trembling knob now [name]. Since I'm sure you're not entirely done yet..."
play sound "images/sounds/lick03.mp3"
lc "He does STILL feel as hard as a titanium bar..."
scene levelthreesomepresex01 with dissolve
play sound "images/sounds/kiss.mp3"
cm "Kiss me Lara... And wipe some of that cum off my face while you're at it..."
scene levelthreesomepresex02:
    subpixel True
    xpos 0.0
    linear 6.0 xpos -0.1
with dissolve
mc "Are you done cleaning yourselves lesbian-style? Cos I'm still RARING to go!"
lc "Ooh, is that so? Let's see how POWERFUL that Level 3 cock of yours truly is..."
scene levelthreesomepresex03 with dissolve
lc "First, lift ME up with it..."
mc "No problemo, make yourself comfortable on my 20+ inches trunk..."
scene levelthreesomepresex04:
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
cm "Now let's see if you can lift TWO women at the same time with it..."
mc "There should be enough space."
scene levelthreesomepresex05 with dissolve
play sound "images/sounds/wow.mp3"
cm "Oh, my... You did it sweetie! I'm sitting right on it, no feet touching the ground, just like Lara!"
mc "FUCK YEAH! I'm DA SUPER-HERO! I'm DA SUPERHERO!"
scene levelthreesomepresex06 with dissolve
lc "Do you feel the weight of our bodies on it? Does it hurt?"
scene levelthreesomepresex07 with dissolve
play sound "images/sounds/mangrunt01.mp3" volume 0.75
mc "Does THIS look like it hurts?"
lc "Damn, you can FLEX it?"
mc "Indefinitely! Or at least until the player presses a button..."
play channel1 "images/sounds/moan02.mp3" volume 0.5
scene threesomedicklift
pause
stop channel1
scene levelthreesomepresex06 with dissolve
lc "Mmmh, carry us like that to the bed."
scene levelthreesomepresex08:
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
mc "Final station, all passengers please disembark."
scene levelthreesomepresex09 with dissolve
cm "Ooh, let us get ready for the rest of the trip then!"
scene levelthreesomepresex10 with dissolve
play sound "images/sounds/moan01.mp3" volume 0.75
lc "Which includes you POUNDING OUR ASSES with that massive weapon of yours..."
cm "Our asses? You're MUCH nastier than I expected you to be Lara!"
scene levelthreesomepresex11:
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
lc "Come on SUPER-STUD, it's time for you to PICK A HOLE TO DESTROY!"

scene levelthreesomepresex12:
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
mc "Oh fuck, they both look so enticing... Which one to pick..."
menu:
    "Pound Lara's ass":
        scene levelthreesomelaraprefuck01:
            subpixel True
            xpos -0.01 ypos -0.01 zoom 1
            linear 6 xpos -0.05 ypos -0.05 zoom 1.05
        with dissolve
        play sound "images/sounds/thud.mp3" volume 0.75
        mc "Such a hot little ass for my big cock... Mmmh... Let's see if it fits."
        scene levellaraassbackstart with dissolve
        play sound "images/sounds/moan05.mp3" volume 0.75
        lc "Oooh... It's so big... And already so DEEP!"
        mc "Not deep enough to my liking... Let's POUND THAT ASS!"
        jump LevelLaraAssSlowNew
    "Pound Carol's ass":
        scene levelthreesomemilfprefuck01:
            subpixel True
            xpos -0.01 ypos -0.01 zoom 1
            linear 6 xpos -0.05 ypos -0.05 zoom 1.05
        with dissolve
        mc "Such a curvy thick muscular ass... Mmmh... Let's see if it fits now that I'm level THREE."
        scene levelmilfassbackstart with dissolve
        play sound "images/sounds/moan04.ogg"
        cm "Oooh sweetie... You're stretching your landlady's hole so much! AAH!"
        mc "Not enough to my liking... I'm gonna POUND THAT ASS!"        
        jump LevelMILFAssSlowNew

label LevelLaraAssSlowNew:
$ levelswitchnew = False
$ levelaraassfastnew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
play channel2 "images/sounds/womansex03.mp3"
scene levellaraassbackslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
if levelaraassslownew == False:
    lc "Oh blimey, you're so GIGANTIC. But I love how it feels sliding inside my filthy ass like that..."
    $ levelaraassslownew = True
show faster:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitchnew == False:
    show switch:
        xpos 1750 ypos 1020
call screen levelaraassslownew()
screen levelaraassslownew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraAssFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelLaraAssPOVSlowNew")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelLaraAssFrontSlowNew")
    if levelswitchnew == False:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelLaraSwitchNew")

label LevelLaraAssFastNew:
$ levelaraassslownew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levelaraassfastnew == False:
    mc "You're a nasty slut aren't you Lara? I'm going to give it to you even FASTER then!"
    $ levelaraassfastnew = True
play channel2 "images/sounds/womansex04.mp3" volume 0.75
scene levellaraassbackfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitchnew == False:
    show switch:
        xpos 1750 ypos 1020
call screen levelaraassfastnew()
screen levelaraassfastnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraAssSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelLaraAssPOVFastNew")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelLaraAssFrontFastNew")
    if levelswitchnew == False:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelLaraSwitchNew")

label LevelLaraAssPOVSlowNew:
$ levelaraassfastnew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
play channel2 "images/sounds/womansex03.mp3"
scene levellaraasspovslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
if levelaraassslownew == False:
    lc "Oh blimey, you're so GIGANTIC. But I love how it feels sliding inside my filthy ass like that..."
    $ levelaraassslownew = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitchnew:
    show cum:
        xpos 1750 ypos 1020
call screen levelaraassslowpovnew()
screen levelaraassslowpovnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraAssPOVFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraAssSlowNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraAssFrontSlowNew")
    if levelswitchnew:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelLaraCumNew")

label LevelLaraAssPOVFastNew:
$ levelaraassslownew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levelaraassfastnew == False:
    mc "You're a nasty slut aren't you Lara? I'm going to give it to you even FASTER then!"
    $ levelaraassfastnew = True
play channel2 "images/sounds/womansex04.mp3" volume 0.75
scene levellaraasspovfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitchnew:
    show cum:
        xpos 1750 ypos 1020
call screen levelaraassfastpovnew()
screen levelaraassfastpovnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraAssPOVSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraAssFastNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraAssFrontFastNew")
    if levelswitchnew:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelLaraCumNew")

label LevelLaraAssFrontSlowNew:
$ levelaraassfastnew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
play channel2 "images/sounds/womansex03.mp3"
scene levellaraassfrontslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
if levelaraassslownew == False:
    lc "Oh blimey, you're so GIGANTIC. But I love how it feels sliding inside my filthy ass like that..."
    $ levelaraassslownew = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levelaraassslowfrontnew()
screen levelaraassslowfrontnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraAssFrontFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraAssSlowNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraAssPOVSlowNew")

label LevelLaraAssFrontFastNew:
$ levelaraassslownew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levelaraassfastnew == False:
    mc "You're a nasty slut aren't you Lara? I'm going to give it to you even FASTER then!"
    $ levelaraassfastnew = True
play channel2 "images/sounds/womansex04.mp3" volume 0.75
scene levellaraassfrontfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levelaraassfastfrontnew()
screen levelaraassfastfrontnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraAssFrontSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraAssFastNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraAssPOVFastNew")

label LevelLaraSwitchNew:
hide pov
hide assview
hide faster
hide slower
hide front
hide cum
hide switch
$ levelswitchnew = True
mc "Uuuh, I've gotta switch or that ass is going to make me CU-UMMMM!"
cm "Then come over and let MY landlady ass get you over the edge my super-hung tenant!"
stop channel2
scene levelthreesomemilfprefuck01:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
mc "Fuck yeah..."
cm "Come on do it, stick it in me please [name]!"
scene levelmilfassbackstart with dissolve
play sound "images/sounds/moan05.mp3"
cm "OOoh, so BIG... Such a lovely big, fat huge monstercock. FUCK ME WITH IT!"
jump LevelMILFAssSlowNew

label LevelLaraCumNew:
hide pov
hide assview
hide faster
hide slower
hide front
hide switch
hide cum
mc "That's it... Lara, your ass is about to make me..."
stop channel2
scene levelthreesomelaracum01a with dissolve
play sound "images/sounds/splooge02.mp3" volume 0.5
play channel1 "images/v031/boyorgasm02.mp3" volume 0.75
play channel2 "images/sounds/womancum02.mp3"
mc "...CU-UUU-UUUM!!!"
window hide
with fastflash
lc "Yes, YES!!!"
scene levelthreesomelaracum02a with dissolve
play sound "images/sounds/splooge01.mp3"
lc "You're filling me up so good! AAAH!!!"
window hide
with hpunch
mc "RHAAA!!! SUPER-LOAD ON THE WAY!!!"
scene levelthreesomelaracum03a:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/splooge02.mp3"
cm "Keep pumping her full [name], let her have it!"
window hide
with fastflash
mc "I am, I am!!!"
scene levelthreesomelaracum04a:
    subpixel True
    xpos 0.0
    linear 6.0 xpos -0.1
with dissolve
mc "Here, take the rest of my nutsauce all over your back, AAAH!!!!"
window hide
with vpunch
lc "I'm being PLASTERED in young thick semen!"
cm "What about me? I want some cum too please!"
scene levelthreesomelaracum05 with dissolve
play sound "images/sounds/splooge01.mp3"
mc "There you are Captain MILF! RHAAA!"
window hide
with fastflash
cm "You STILL had THAT much for me? I'm getting CAKED in your potent juices too!"
stop channel2
stop channel1
scene levelthreesomelaraprefuckcum01:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/panting.mp3"
mc "Oh fuck, I came so much... But I'm STILL HARD!"
menu:
    "Pound Lara some more":
        scene levellaracumassbackstart with dissolve
        play sound "images/sounds/moan05.mp3" volume 0.75
        lc "Oh God, I don't know if I can take much more of that huge c..."
        jump LevelLaraCumAssSlowNew
    "Pound Carol again":
        scene levelthreesomemilfprefuck01:
            subpixel True
            xpos -0.01 ypos -0.01 zoom 1
            linear 6 xpos -0.05 ypos -0.05 zoom 1.05
        with dissolve
        mc "I'm back for YOUR hole Carol..."
        scene levelmilfcumassbackstart with dissolve
        play sound "images/sounds/moan04.ogg"
        cm "That huge cock of yours feels so hard inside me, how can that b..."
        jump LevelMILFCumAssSlowNew

label LevelMILFAssSlowNew:
$ levemilfassfastnew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
play channel2 "images/sounds/womansex01.mp3"
scene levelmilfassbackslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
if levemilfassslownew == False:
    cm "That's sssoo good [hero]... You're such a sweet super-hero to be fucking your League Captain's ass like that..."
    $ levemilfassslownew = True
show faster:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitchnew == False:
    show switch:
        xpos 1750 ypos 1020
call screen levemilfassslownew()
screen levemilfassslownew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFAssFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelMILFAssPOVSlowNew")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelMILFAssFrontSlowNew")
    if levelswitchnew == False:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelMILFSwitchNew")

label LevelMILFAssFastNew:
$ levemilfassslownew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levemilfassfastnew == False:
    mc "That tight milfy ass deserves a FASTER pounding from my SUPER-FUCKPOLE!"
    $ levemilfassfastnew = True
play channel2 "images/v031/womansex07.mp3"
scene levelmilfassbackfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitchnew == False:
    show switch:
        xpos 1750 ypos 1020
call screen levemilfassfastnew()
screen levemilfassfastnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFAssSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelMILFAssPOVFastNew")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelMILFAssFrontFastNew")
    if levelswitchnew == False:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelMILFSwitchNew")

label LevelMILFAssPOVSlowNew:
$ levemilfassfastnew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
play channel2 "images/sounds/womansex01.mp3"
scene levelmilfasspovslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
if levemilfassslownew == False:
    cm "That's sssoo good [hero]... You're such a sweet super-hero to be fucking your League Captain's ass like that..."
    $ levemilfassslownew = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitchnew:
    show cum:
        xpos 1750 ypos 1020
call screen levemilfassslowpovnew()
screen levemilfassslowpovnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFAssPOVFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFAssSlowNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFAssFrontSlowNew")
    if levelswitchnew:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelMILFCumNew")

label LevelMILFAssPOVFastNew:
$ levemilfassslownew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levemilfassfastnew == False:
    mc "That tight milfy ass deserves a FASTER pounding from my SUPER-FUCKPOLE!"
    $ levemilfassfastnew = True
play channel2 "images/v031/womansex07.mp3"
scene levelmilfasspovfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitchnew:
    show cum:
        xpos 1750 ypos 1020
call screen levemilfassfastpovnew()
screen levemilfassfastpovnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFAssPOVSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFAssFastNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFAssFrontFastNew")
    if levelswitchnew:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelMILFCumNew")

label LevelMILFAssFrontSlowNew:
$ levemilfassfastnew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
play channel2 "images/sounds/womansex01.mp3"
scene levelmilfassfrontslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
if levemilfassslownew == False:
    cm "That's sssoo good [hero]... You're such a sweet super-hero to be fucking your League Captain's ass like that..."
    $ levemilfassslownew = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levemilfassslowfrontnew()
screen levemilfassslowfrontnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFAssFrontFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFAssSlowNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFAssPOVSlowNew")

label LevelMILFAssFrontFastNew:
$ levemilfassslownew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levemilfassfastnew == False:
    mc "That tight milfy ass deserves a FASTER pounding from my SUPER-FUCKPOLE!"
    $ levemilfassfastnew = True
play channel2 "images/v031/womansex07.mp3"
scene levelmilfassfrontfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levemilfassfastfrontnew()
screen levemilfassfastfrontnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFAssFrontSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFAssFastNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFAssPOVFastNew")

label LevelMILFSwitchNew:
hide pov
hide assview
hide faster
hide slower
hide front
hide switch
hide cum
mc "Uuuh, I've gotta switch or that ass is going to make me CU-UMMMM!"
lc "Then come and ram that baseball bat inside my hole and dump your homerun load in there!"
$ levelswitchnew = True
stop channel2
scene levelthreesomelaraprefuck01:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
mc "Damn Lara, you're making me so horny..."
lc "Well, don't just stand there with your dick in your hand, STICK IN ME!"
scene levellaraassbackstart with dissolve
play sound "images/sounds/moan05.mp3"
lc "OOoh... For Queen and Country, I'll take it balls deep!"
jump LevelLaraAssSlowNew

label LevelMILFCumNew:
hide pov
hide assview
hide faster
hide slower
hide front
hide switch
hide cum
$ levelswitchnew = True
mc "That's it Carol... I'm too close now, your ass is just too..."
stop channel2
scene levelthreesomemilfcum01a with dissolve
play sound "images/sounds/splooge02.mp3" volume 0.5
play channel1 "images/v031/boyorgasm02.mp3" volume 0.75
play channel2 "images/sounds/womancum02.mp3"
mc "...GOO-OOO-OOD!!!"
window hide
with fastflash
cm "Oooh, I can feel your heavy jets filling up my backside! AAH!"
scene levelthreesomemilfcum02a with dissolve
play sound "images/sounds/splooge01.mp3"
cm "Keep filling up your landlady, I need Super-Virile Strength to recover from this!"
window hide
with hpunch
mc "Here you are Carol, take my hot nutsauce!!!"
scene levelthreesomemilfcum03a:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/splooge02.mp3"
mc "RHAAAA!!!"
window hide
with fastflash
lc "Blimey, he's really pumping you absolutely FULL!"
scene levelthreesomemilfcum04a:
    subpixel True
    xpos 0.0
    linear 6.0 xpos -0.1
with dissolve
play sound "images/sounds/splooge02.mp3"
if age >= 20:
    lc "And now he's showering your back again with monstrous jets of boyspunk!"
if age == 18 or age == 19:
    lc "And now he's showering your back again with monstrous jets of teenage boyspunk!"
window hide
with vpunch
mc "NEED TO... UNLOAD... AAAAH!!!"
scene levelthreesomemilfcum05 with dissolve
cm "Look at how much ball-batter he still has left in those cum boulders!"
window hide
with fastflash
play sound "images/sounds/splat.ogg" volume 0.5
lc "I can't see but I can feel the heavy spurts splattering across my back!!!"
stop channel2
stop channel1
scene levelthreesomemilfprefuckcum01:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/panting.mp3"
cm "The unending streams have finally stopped.... And we're caked in his cum."
menu:
    "Pound Carol some more":
        mc "Then get ready for more Carol, because MORE IS COMING!"
        scene levelmilfcumassbackstart with dissolve
        play sound "images/sounds/moan04.ogg"
        cm "That huge cock of yours feels so hard inside me, how can that b..."
        jump LevelMILFCumAssSlowNew
    "Pound Lara again":
        scene levelthreesomelaraprefuckcum01:
            subpixel True
            xpos -0.01 ypos -0.01 zoom 1
            linear 6 xpos -0.05 ypos -0.05 zoom 1.05
        with dissolve
        play sound "images/sounds/thud.mp3" volume 0.75
        mc "Spread those asscheeks wide for me Lara, because I ain't done BY A LONG SHOT!"        
        scene levellaracumassbackstart with dissolve
        play sound "images/sounds/moan05.mp3" volume 0.75
        lc "Oh God, I don't know if I can take much more of that huge c..."
        jump LevelLaraCumAssSlowNew

label LevelLaraCumAssSlowNew:
$ levelaracumassfastnew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
play channel2 "images/sounds/womansex03.mp3"
scene levellaracumassbackslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
if levelaracumassslownew == False:
    lc "You're fucking me AGAIN! My ass is taking such a SUPER-POUNDING!"
    $ levelaracumassslownew = True
show faster:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
show switch:
    xpos 1750 ypos 1020
call screen levelaracumassslownew()
screen levelaracumassslownew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraCumAssFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelLaraCumAssPOVSlowNew")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelLaraCumAssFrontSlowNew")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelLaraCumSwitchNew")

label LevelLaraCumAssFastNew:
$ levelaracumassslownew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levelaracumassfastnew == False:
    mc "You want some more Lara? You want it HARDER AND FASTER? Here you go!"
    $ levelaracumassfastnew = True
play channel2 "images/sounds/womansex04.mp3" volume 0.75
scene levellaracumassbackfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
show switch:
    xpos 1750 ypos 1020
call screen levelaracumassfastnew()
screen levelaracumassfastnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraCumAssSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelLaraCumAssPOVFastNew")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelLaraCumAssFrontFastNew")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelLaraCumSwitchNew")

label LevelLaraCumAssPOVSlowNew:
$ levelaracumassfastnew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
play channel2 "images/sounds/womansex03.mp3"
scene levellaracumasspovslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
if levelaracumassslownew == False:
    lc "You're fucking me AGAIN! My ass is taking such a SUPER-POUNDING!"
    $ levelaracumassslownew = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
show cum:
    xpos 1750 ypos 1020
call screen levelaracumassslowpovnew()
screen levelaracumassslowpovnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraCumAssPOVFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssSlowNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssFrontSlowNew")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelLaraCumAgainNew")

label LevelLaraCumAssPOVFastNew:
$ levelaracumassslownew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levelaracumassfastnew == False:
    mc "You want some more Lara? You want it HARDER AND FASTER? Here you go!"
    $ levelaracumassfastnew = True
play channel2 "images/sounds/womansex04.mp3" volume 0.75
scene levellaracumasspovfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
show cum:
    xpos 1750 ypos 1020
call screen levelaracumassfastpovnew()
screen levelaracumassfastpovnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraCumAssPOVSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssFastNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssFrontFastNew")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelLaraCumAgainNew")

label LevelLaraCumAssFrontSlowNew:
$ levelaracumassfastnew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
play channel2 "images/sounds/womansex03.mp3"
scene levellaracumassfrontslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
if levelaracumassslownew == False:
    lc "You're fucking me AGAIN! My ass is taking such a SUPER-POUNDING!"
    $ levelaracumassslownew = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levelaracumassslowfrontnew()
screen levelaracumassslowfrontnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraCumAssFrontFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssSlowNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssPOVSlowNew")

label LevelLaraCumAssFrontFastNew:
$ levelaracumassslownew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levelaracumassfastnew == False:
    mc "You want some more Lara? You want it HARDER AND FASTER? Here you go!"
    $ levelaracumassfastnew = True
play channel2 "images/sounds/womansex04.mp3" volume 0.75
scene levellaracumassfrontfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levelaracumassfastfrontnew()
screen levelaracumassfastfrontnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraCumAssFrontSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssFastNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssPOVFastNew")

label LevelLaraCumSwitchNew:
hide pov
hide assview
hide faster
hide slower
hide front
hide cum
hide switch
$ levelswitchnew = True
mc "Uuuh, I've gotta switch or that ass is going to make me CU-UMMMM again!"
cm "Then come over and let MY landlady ass get you over the edge my super-hung tenant!"
stop channel2
scene levelthreesomemilfprefuckcum01:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
mc "Fuck yeah..."
cm "Come on do it, stick it in me please again [name]!"
scene levelmilfcumassbackstart with dissolve
play sound "images/sounds/moan05.mp3"
cm "OOoh, so BIG... Such a lovely big, fat huge monstercock. FUCK ME WITH IT!"
jump LevelMILFCumAssSlowNew

label LevelLaraCumAgainNew:
$ levelaracumassslownew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum    
mc "That's it... Lara, your ass is about to make me..."
stop channel2
scene levelthreesomelaracum01b with dissolve
play sound "images/sounds/splooge02.mp3" volume 0.5
play channel1 "images/v031/boyorgasm02.mp3" volume 0.75
play channel2 "images/sounds/womancum02.mp3"
mc "...CU-UUU-UUUM!!!"
window hide
with fastflash
lc "Yes, YES!!!"
scene levelthreesomelaracum02b with dissolve
play sound "images/sounds/splooge01.mp3"
lc "You're filling me up so good! AAAH!!!"
window hide
with hpunch
mc "RHAAA!!! SUPER-LOAD ON THE WAY!!!"
scene levelthreesomelaracum03b:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/splooge02.mp3"
cm "Keep pumping her full [name], let her have it!"
window hide
with fastflash
mc "I am, I am!!!"
scene levelthreesomelaracum04b:
    subpixel True
    xpos 0.0
    linear 6.0 xpos -0.1
with dissolve
mc "Here, take the rest of my nutsauce all over your back, AAAH!!!!"
window hide
with vpunch
lc "I'm being PLASTERED in young thick semen!"
cm "What about me? I want some cum too please!"
scene levelthreesomelaracum05 with dissolve
play sound "images/sounds/splooge01.mp3"
mc "There you are Captain MILF! RHAAA!"
window hide
with fastflash
cm "You STILL had THAT much for me? I'm getting CAKED in your potent juices too!"
stop channel2
stop channel1
scene levelthreesomelaraprefuckcum01:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/panting.mp3"
mc "Oh fuck, I came so much again... But I'm STILL HARD!"
menu:
    "Pound Lara some more":
        scene levellaracumassbackstart with dissolve
        play sound "images/sounds/moan05.mp3" volume 0.75
        lc "Oh God, I don't know if I can take much more of that huge c..."
        jump LevelLaraCumAssSlowNew
    "Pound Carol again":
        scene levelthreesomemilfprefuckcum01:
            subpixel True
            xpos -0.01 ypos -0.01 zoom 1
            linear 6 xpos -0.05 ypos -0.05 zoom 1.05
        with dissolve
        mc "I'm back again for your hole Carol..."
        scene levelmilfcumassbackstart with dissolve
        play sound "images/sounds/moan04.ogg"
        cm "That huge cock of yours feels so hard inside me, how can that b..."
        jump LevelMILFCumAssSlowNew
    "Call it a night":
        mc "I'll give you a respite. Because I choose to, not because I have to."
        $ renpy.end_replay()
        jump Main

label LevelMILFCumAssSlowNew:
$ levemilfcumassfastnew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
play channel2 "images/sounds/womansex01.mp3"
scene levelmilfcumassbackslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
if levemilfcumassslownew == False:
    cm "I'm CAKED in your slimy splooge and you're STILL pounding me? You're such a SUPER-STUD [name]!"
    $ levemilfcumassslownew = True
show faster:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
show switch:
    xpos 1750 ypos 1020
call screen levemilfcumassslownew()
screen levemilfcumassslownew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFCumAssFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelMILFCumAssPOVSlowNew")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelMILFCumAssFrontSlowNew")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelMILFCumSwitchNew")

label LevelMILFCumAssFastNew:
$ levemilfcumassslownew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levemilfcumassfastnew == False:
    mc "I ain't done with your tight ass Captain MILF! Gotta fuck it FASTER!!!"
    $ levemilfcumassfastnew = True
play channel2 "images/v031/womansex07.mp3"
scene levelmilfcumassbackfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
show switch:
    xpos 1750 ypos 1020
call screen levemilfcumassfastnew()
screen levemilfcumassfastnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFCumAssSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelMILFCumAssPOVFastNew")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelMILFCumAssFrontFastNew")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelMILFCumSwitchNew")

label LevelMILFCumAssPOVSlowNew:
$ levemilfcumassfastnew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
play channel2 "images/sounds/womansex01.mp3"
scene levelmilfcumasspovslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
if levemilfcumassslownew == False:
    cm "I'm CAKED in your slimy splooge and you're STILL pounding me? You're such a SUPER-STUD [name]!"
    $ levemilfcumassslownew = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
show cum:
    xpos 1750 ypos 1020
call screen levemilfcumassslowpovnew()
screen levemilfcumassslowpovnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFCumAssPOVFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssSlowNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssFrontSlowNew")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelMILFCumAgainNew")

label LevelMILFCumAssPOVFastNew:
$ levemilfcumassslownew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levemilfcumassfastnew == False:
    mc "I ain't done with your tight ass Captain MILF! Gotta fuck it FASTER!!!"
    $ levemilfcumassfastnew = True
play channel2 "images/v031/womansex07.mp3"
scene levelmilfcumasspovfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
show cum:
    xpos 1750 ypos 1020
call screen levemilfcumassfastpovnew()
screen levemilfcumassfastpovnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFCumAssPOVSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssFastNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssFrontFastNew")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelMILFCumAgainNew")

label LevelMILFCumAssFrontSlowNew:
$ levemilfcumassfastnew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
play channel2 "images/sounds/womansex01.mp3"
scene levelmilfcumassfrontslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
if levemilfcumassslownew == False:
    cm "I'm CAKED in your slimy splooge and you're STILL pounding me? You're such a SUPER-STUD [name]!"
    $ levemilfcumassslownew = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levemilfcumassslowfrontnew()
screen levemilfcumassslowfrontnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFCumAssFrontFastNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssSlowNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssPOVSlowNew")

label LevelMILFCumAssFrontFastNew:
$ levemilfcumassslownew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levemilfcumassfastnew == False:
    mc "I ain't done with your tight ass Captain MILF! Gotta fuck it FASTER!!!"
    $ levemilfcumassfastnew = True
play channel2 "images/v031/womansex07.mp3"
scene levelmilfcumassfrontfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levemilfcumassfastfrontnew()
screen levemilfcumassfastfrontnew():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFCumAssFrontSlowNew")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssFastNew")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssPOVFastNew")

label LevelMILFCumSwitchNew:
hide pov
hide assview
hide faster
hide slower
hide front
hide switch
hide cum
mc "Uuuh, I've gotta switch or that ass is going to make me CU-UMMMM again!"
lc "Then come and ram that baseball bat inside my hole and dump your homerun load in there!"
$ levelswitchnew = True
stop channel2
scene levelthreesomelaraprefuckcum01:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
mc "Damn Lara, you're making me so horny..."
lc "Well, don't just stand there with your dick in your hand, STICK IT IN ME!"
scene levellaracumassbackstart with dissolve
play sound "images/sounds/moan05.mp3"
lc "OOoh... For Queen and Country, I'll take it balls deep!"
jump LevelLaraCumAssSlowNew

label LevelMILFCumAgainNew:
$ levemilfcumassslownew = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum    
mc "That's it Carol... I'm too close now, your ass is just too..."
stop channel2
scene levelthreesomemilfcum01b with dissolve
play sound "images/sounds/splooge02.mp3" volume 0.5
play channel1 "images/v031/boyorgasm02.mp3" volume 0.75
play channel2 "images/sounds/womancum02.mp3"
mc "...GOO-OOO-OOD!!!"
window hide
with fastflash
cm "Oooh, I can feel your heavy jets filling up my backside! AAH!"
scene levelthreesomemilfcum02b with dissolve
play sound "images/sounds/splooge01.mp3"
cm "Keep filling up your landlady, I need Super-Virile Strength to recover from this!"
window hide
with hpunch
mc "Here you are Carol, take my hot nutsauce!!!"
scene levelthreesomemilfcum03b:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/splooge02.mp3"
mc "RHAAAA!!!"
window hide
with fastflash
lc "Blimey, he's really pumping you absolutely FULL!"
scene levelthreesomemilfcum04b:
    subpixel True
    xpos 0.0
    linear 6.0 xpos -0.1
with dissolve
play sound "images/sounds/splooge02.mp3"
if age >= 20:
    lc "And now he's showering your back again with monstrous jets of boyspunk!"
if age == 18 or age == 19:
    lc "And now he's showering your back again with monstrous jets of teenage boyspunk!"
window hide
with vpunch
mc "NEED TO... UNLOAD... AAAAH!!!"
scene levelthreesomemilfcum05 with dissolve
cm "Look at how much ball-batter he still has left in those cum boulders!"
window hide
with fastflash
play sound "images/sounds/splat.ogg" volume 0.5
lc "I can't see but I can feel the heavy spurts splattering across my back!!!"
stop channel2
stop channel1
scene levelthreesomemilfprefuckcum01:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/panting.mp3"
cm "The poor boy is finally done.... And we're caked in his cum."
menu:
    "Pound Carol some more":
        mc "Oh no Carol, I'm NOT DONE. I'm STILL RARING TO GO!"
        scene levelmilfcumassbackstart with dissolve
        play sound "images/sounds/moan04.ogg"
        cm "That huge cock of yours feels so hard inside me, how can that b..."
        jump LevelMILFCumAssSlowNew
    "Pound Lara again":
        scene levelthreesomelaraprefuckcum01:
            subpixel True
            xpos -0.01 ypos -0.01 zoom 1
            linear 6 xpos -0.05 ypos -0.05 zoom 1.05
        with dissolve
        play sound "images/sounds/thud.mp3" volume 0.75
        mc " You're not getting away without another ASS-POUNDING Lara! I'm STILL HARD AND RARING TO GO!"
        scene levellaracumassbackstart with dissolve
        play sound "images/sounds/moan05.mp3" volume 0.75
        lc "Oh God, I don't know if I can take much more of that huge c..."
        jump LevelLaraCumAssSlowNew
    "Call it a night":
        mc "I'll give you a respite. Because I choose to, not because I have to."
        $ renpy.end_replay()
        jump Main
        
