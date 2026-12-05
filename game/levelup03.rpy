label LevelUp03:
$ mclevel03 = True
hide screen calendar
hide screen statscreenicon
hide screen questscreenicon
scene levelup01:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with fade
mc "What's Captain MILF doing on all fours?"
lc "I guess she must be installing the orichalcum cell in her...what's it called? A com-pu-ter, is it?"
scene levelup02 with dissolve
cm "Oh, it's you! The cell is set up, I'm going to test it to see if it can provide enough power to the superhero leveling up device!"
scene levelup03 with dissolve
cm "Yep, it looks good, we can proceed. Just get...naked and walk to the middle platform [name]..."
mc "Err, why are you wearing such a skimpy outfit may I ask?"
scene levelup04:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
cm "Well, I gather that if it works, you'll be so big that I will immediately want you to rape me. So this lingerie set is much easier for you to just rip apart and get on with it."
mc "I like your thinking..."
scene levelup05 with dissolve
lc "So this is it? I had never seen your device, it looks out of this world!"
cm "Thank you Lara. Unfortunately, it is VERY dangerous. I strongly advise you not to stand too close to it when I engage the procedure."
scene levelup06:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
lc "Or WHAT will happen?"
cm "Well, err... I don't know, that's the problem."
scene levelup07:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
mc "I am ready. To level up to Super-Hero LEVEL THREE!"
cm "Oh dear me, he's going to get so BIG if it works..."
scene levelup08 with dissolve
play channel1 "images/sounds/radiation02.mp3" volume 0.5
mc "I'm levitating! Just like last time."
cm "So far so good but I'm seeing some indicators that are flashing red..."
scene levelup09 with dissolve
cm "The computer is showing a slight overheat. Oh, dear me..."
lc "I can't even see anything anymore, is he still there?"
mc "Yes I am! And I can feel the radiations enhancing my... MUSCLES!"
scene levelup10 with dissolve
play channel1 "images/sounds/radiation02.mp3" volume 0.8
play sound "images/sounds/magic.mp3" volume 0.8
mc "AAAH! It hurts so GOOD!"
scene levelup11 with dissolve
cm "My God, the device is in COMPLETE MELTDOWN!"
lc "We shouldn't have messed with these waterpeople, I'm sorry Captain MILF. I should have known better..."
scene levelup12 with dissolve
stop channel1
play sound "images/sounds/winning.mp3"
mc "FUCK YEAH!"
call StudPlus
mc "Alright! TOTAL SUPER-STUD ACTIVATED! And there's more!"
show extrapowermenu at extrapowermenupos
if mcsenses <= 2:
    show supersenses at extrapowerpos01
    show textsenses at extrapowertextpos01
if mccombat <= 2:
    show supercombat at extrapowerpos02
    show textcombat at extrapowertextpos02
if mcresistance <= 2:
    show superresistance at extrapowerpos03
    show textresistance at extrapowertextpos03
if mcagility <= 2:
    show superagility at extrapowerpos04
    show textagility at extrapowertextpos04

call screen level03extrapower()
screen level03extrapower():
    modal True
    if mcsenses <= 2:
        button:
            xpos 1600
            ypos 200
            xysize(80, 80)        
            action Jump ("ExtraSenses02")
    if mccombat <= 2:
        button:
            xpos 1600
            ypos 400
            xysize(80, 80)        
            action Jump ("ExtraCombat02")
    if mcresistance <= 2:
        button:
            xpos 1600
            ypos 600
            xysize(80, 80)        
            action Jump ("ExtraResistance02")
    if mcagility <= 2:
        button:
            xpos 1600
            ypos 800
            xysize(80, 80)        
            action Jump ("ExtraAgility02")

label ExtraSenses02:
scene levelup12
call SensesPlus
jump Level03labNext

label ExtraCombat02:
scene levelup12
call CombatPlus
jump Level03labNext

label ExtraResistance02:
scene levelup12
call ResistancePlus
jump Level03labNext

label ExtraAgility02:
scene levelup12
call AgilityPlus

label Level03labNext:
scene levelup13:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
mc "It definitely worked, Captain MILF. My body is slightly enhanced compared to how it was when I was Level Two. And my monsterdong has grown too..."
cm "I can see that, and I don't think I can...."
lc "I don't notice any major difference. I guess the dev didn't want to go over the top."
mc "Well I can assure you that I am majorly HORNY right now!"
cm "Oh no, he's gonna ra..."
scene levelup14 with dissolve
cm "...pe me."
lc "She passed out! Just by looking at you! What is going on?"
mc "Nothing to worry about, it's her normal reaction to a GIANT cock. I'll carry her to my room and have my ways with her and she'll be back on her feet in no time."
lc "You will do no such perverted thing without me! Count me in!"

label LevelUp03Sex:
play music "images/sounds/sexy14.mp3" volume 0.5
scene level03sex01 with fade
mc "I can't wait to test my NEW Super-Studliness! I hope Captain MILF will wake up soon."
scene level03sex02 with dissolve
mc "Ah, there, she's coming back to her senses."
cm "[name]? What happened?"
mc "You fainted again, Carol. So lie down on the bed for a while."
scene level03sex03 with dissolve
cm "I remember... You leveled up and then I saw your..."
scene level03sex04 with dissolve
cm "... MASSIVE COCK! Uuuh..."
mc "Don't tell me she's gonna pass out again..."
scene level03sex05 with dissolve
play sound "images/sounds/moan03.mp3"
mc "Yep. My level three monstercock clearly is too much to handle for most women, including super-heroines. I'll have to bear that in mind from now on."
scene level03sex06 with dissolve
mc "Well, I guess while I wait for Lara to turn up, I might as well get Carol ready for a hot SEX session..."
scene level03sex07 with dissolve
mc "By removing her bra and exposing her enormous bosom."
scene level03sex08:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
mc "Fuck, she's making my cock so hard... I wonder if I could..."
scene level03sex09 with dissolve
lc "...sleep-fuck her? You do know this is morally highly reprehensible, despite it being a very common occurrence in adult games for some reasons."
scene level03sex10:
    subpixel True
    xoffset 0 yoffset -1400 
    linear 8.0 xoffset -50 yoffset -100
with dissolve
$ renpy.pause(3.0, hard='True')
mc "Lara? Wow, I never saw you in that HOT lingerie set before..."
lc "I keep it for special occasions."
scene level03sex11 with dissolve
lc "And it looks like this IS going to be a SPECIAL occasion! Is she still passed out?"
mc "Err, yeah, I was just about to try and revive her."
scene level03sex12:    
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
lc "Really, and how were you going to proceed? Cock-to-pussy resuscitation?"
mc "No, I'm no lifeguard, I don't know that technique."
scene level03sex13 with dissolve
if age >= 20:
    mc "But I'm pretty sure that when she feels my MASSIVE shaft slapping against her titflesh, she'll get the message..."
if age == 18 or age == 19:
    mc "But I'm pretty sure that when she feels my MASSIVE TEENAGE shaft slapping against her titflesh, she'll get the message..."
scene level03sex14 with dissolve
play sound "images/sounds/thud.mp3"
lc "Ooh, it sounds so HEAVY!"
scene level03sex13 with dissolve
lc "Yeah, keep going, slap her some MORE!"
window hide
play channel1 [ "images/sounds/thud.mp3", "<silence .8>"]
scene milflevelslap
pause
stop channel1
scene level03sex15 with dissolve
cm "Uuh? Oh, it's that cock of yours again..."
mc "That's right, but you need to stay awake this time. Apparently, I can't sleep-fuck anyone anymore according to American Sexpress."
cm "I need to... concentrate. I can do it, I am Captain MILF!"
scene level03sex16:    
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
lc "She's about to scissor that behemoth of yours. She wants to make it EXPLODE with warm creamy jizz I bet."
scene level03sex17 with dissolve
lc "I'll get out of this bra and panties, cos I want to SEE THAT!"
scene level03sex18:
    subpixel True
    xoffset 0 yoffset 0
    linear 8.0 xoffset -50 yoffset -1400
with dissolve
$ renpy.pause(3.0, hard='True')
lc "I'm going to make myself nice and wet for you [name]..."
mc "You'd better be cos I estimate my dong at a full twenty inches ROCK-HARD now!"
cm "Oh God, so big ssoo so big..."
scene milflevelfootscenestart with dissolve
lc "You can do it Carol, make that donkey-dick come all over the place, let's see how much spunk he has in his level 3 cum factories!"                                                                                                                            
play channel1 "images/sounds/wank.mp3"
play channel2 "images/sounds/boymoan04.mp3"

label MilfLevelFootSlow:
$ milflevelfootfast = False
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
call screen milflevelfootslow()
screen milflevelfootslow():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("MilfLevelFootFast")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("MilfLevelFootPOVSlow")

label MilfLevelFootFast:
hide slower
hide faster
hide nexticon
hide assview
hide pov
if milflevelfootfast == False:
    mc "I need to ram my dong between those hot thighs FASTER now!"
    $ milflevelfootfast = True
scene milflevelfootscenefastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show nexticon:
    xpos 1750 ypos 1020
show pov:
    xpos 1700 ypos 500
call screen milflevelfootfast()
screen milflevelfootfast():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("MilfLevelFootSlow")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("MilfLevelFootPOVFast")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("MilfLevelFootEnd")

label MilfLevelFootPOVSlow:
$ milflevelfootfast = False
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
call screen milflevelfootslowpov()
screen milflevelfootslowpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("MilfLevelFootPOVFast")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("MilfLevelFootSlow")

label MilfLevelFootPOVFast:
hide slower
hide faster
hide nexticon
hide assview
hide pov
if milflevelfootfast == False:
    mc "I need to ram my dong between those hot thighs FASTER now!"
    $ milflevelfootfast = True
scene milflevelfootpovfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show nexticon:
    xpos 1750 ypos 1020
show assview:
    xpos 1700 ypos 500
call screen milflevelfootfastpov()
screen milflevelfootfastpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("MilfLevelFootPOVSlow")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("MilfLevelFootFast")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("MilfLevelFootEnd")

label MilfLevelFootEnd:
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

label LaraTitfuckSlow:
$ laratitfuckfast = False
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
call screen laratitfuckslow()
screen laratitfuckslow():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LaraTitfuckFast")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LaraTitfuckPOVSlow")

label LaraTitfuckFast:
hide slower
hide faster
hide nexticon
hide assview
hide pov
if laratitfuckfast == False:
    lc "You want me to go faster [name]? You want to slide that MONSTERCOCK of yours even more POWERFULLY between my mounds?"
    $ laratitfuckfast = True
scene laratitfuckscenefastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show nexticon:
    xpos 1750 ypos 1020
show pov:
    xpos 1700 ypos 500
call screen laratitfuckfast()
screen laratitfuckfast():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LaraTitfuckSlow")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LaraTitfuckPOVFast")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LaraTitfuckEnd")

label LaraTitfuckPOVSlow:
$ laratitfuckfast = False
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
call screen laratitfuckslowpov()
screen laratitfuckslowpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LaraTitfuckPOVFast")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LaraTitfuckSlow")

label LaraTitfuckPOVFast:
hide slower
hide faster
hide nexticon
hide assview
hide pov
if laratitfuckfast == False:
    lc "You want me to go faster [name]? You want to slide that MONSTERCOCK of yours even more POWERFULLY between my mounds?"
    $ laratitfuckfast = True
scene laratitfuckpovfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show nexticon:
    xpos 1750 ypos 1020
show assview:
    xpos 1700 ypos 500
call screen laratitfuckfastpov()
screen laratitfuckfastpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LaraTitfuckPOVSlow")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LaraTitfuckFast")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LaraTitfuckEnd")

label LaraTitfuckEnd:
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

label LevelDoubleTitSlow:
$ leveldoubletitfast = False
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
call screen leveldoubletitslow()
screen leveldoubletitslow():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelDoubleTitFast")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelDoubleTitPOVSlow")

label LevelDoubleTitFast:
hide slower
hide faster
hide nexticon
hide backicon
hide pov
if leveldoubletitfast == False:
    cm "I think he wants us to rub our big breasts against his huge pole even faster..."
    $ leveldoubletitfast = True
scene leveldoubletitbackfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show nexticon:
    xpos 1750 ypos 1020
show pov:
    xpos 1700 ypos 500
call screen leveldoubletitfast()
screen leveldoubletitfast():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelDoubleTitSlow")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelDoubleTitPOVFast")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelDoubleTitEnd")

label LevelDoubleTitPOVSlow:
$ leveldoubletitfast = False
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
call screen leveldoubletitslowpov()
screen leveldoubletitslowpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelDoubleTitPOVFast")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelDoubleTitSlow")

label LevelDoubleTitPOVFast:
hide slower
hide faster
hide nexticon
hide backicon
hide pov
if leveldoubletitfast == False:
    cm "I think he wants us to rub our big breasts against his huge pole even faster..."
    $ leveldoubletitfast = True
scene leveldoubletitpovfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show nexticon:
    xpos 1750 ypos 1020
show backicon:
    xpos 1700 ypos 500
call screen leveldoubletitfastpov()
screen leveldoubletitfastpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelDoubleTitPOVSlow")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelDoubleTitFast")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelDoubleTitEnd")

label LevelDoubleTitEnd:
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
        jump LevelLaraAssSlow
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
        jump LevelMILFAssSlow

label LevelLaraAssSlow:
$ levelaraassfast = False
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
if levelaraassslow == False:
    lc "Oh blimey, you're so GIGANTIC. But I love how it feels sliding inside my filthy ass like that..."
    $ levelaraassslow = True
show faster:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitch == False:
    show switch:
        xpos 1750 ypos 1020
call screen levelaraassslow()
screen levelaraassslow():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraAssFast")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelLaraAssPOVSlow")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelLaraAssFrontSlow")
    if levelswitch == False:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelLaraSwitch")

label LevelLaraAssFast:
$ levelaraassslow = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levelaraassfast == False:
    mc "You're a nasty slut aren't you Lara? I'm going to give it to you even FASTER then!"
    $ levelaraassfast = True
play channel2 "images/sounds/womansex04.mp3" volume 0.75
scene levellaraassbackfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitch == False:
    show switch:
        xpos 1750 ypos 1020
call screen levelaraassfast()
screen levelaraassfast():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraAssSlow")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelLaraAssPOVFast")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelLaraAssFrontFast")
    if levelswitch == False:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelLaraSwitch")

label LevelLaraAssPOVSlow:
$ levelaraassfast = False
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
if levelaraassslow == False:
    lc "Oh blimey, you're so GIGANTIC. But I love how it feels sliding inside my filthy ass like that..."
    $ levelaraassslow = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitch:
    show cum:
        xpos 1750 ypos 1020
call screen levelaraassslowpov()
screen levelaraassslowpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraAssPOVFast")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraAssSlow")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraAssFrontSlow")
    if levelswitch:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelLaraCum")

label LevelLaraAssPOVFast:
$ levelaraassslow = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levelaraassfast == False:
    mc "You're a nasty slut aren't you Lara? I'm going to give it to you even FASTER then!"
    $ levelaraassfast = True
play channel2 "images/sounds/womansex04.mp3" volume 0.75
scene levellaraasspovfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitch:
    show cum:
        xpos 1750 ypos 1020
call screen levelaraassfastpov()
screen levelaraassfastpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraAssPOVSlow")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraAssFast")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraAssFrontFast")
    if levelswitch:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelLaraCum")

label LevelLaraAssFrontSlow:
$ levelaraassfast = False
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
if levelaraassslow == False:
    lc "Oh blimey, you're so GIGANTIC. But I love how it feels sliding inside my filthy ass like that..."
    $ levelaraassslow = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levelaraassslowfront()
screen levelaraassslowfront():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraAssFrontFast")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraAssSlow")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraAssPOVSlow")

label LevelLaraAssFrontFast:
$ levelaraassslow = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levelaraassfast == False:
    mc "You're a nasty slut aren't you Lara? I'm going to give it to you even FASTER then!"
    $ levelaraassfast = True
play channel2 "images/sounds/womansex04.mp3" volume 0.75
scene levellaraassfrontfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levelaraassfastfront()
screen levelaraassfastfront():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraAssFrontSlow")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraAssFast")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraAssPOVFast")

label LevelLaraSwitch:
hide pov
hide assview
hide faster
hide slower
hide front
hide cum
hide switch
$ levelswitch = True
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
jump LevelMILFAssSlow

label LevelLaraCum:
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
        jump LevelLaraCumAssSlow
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
        jump LevelMILFCumAssSlow

label LevelMILFAssSlow:
$ levemilfassfast = False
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
if levemilfassslow == False:
    cm "That's sssoo good [hero]... You're such a sweet super-hero to be fucking your League Captain's ass like that..."
    $ levemilfassslow = True
show faster:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitch == False:
    show switch:
        xpos 1750 ypos 1020
call screen levemilfassslow()
screen levemilfassslow():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFAssFast")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelMILFAssPOVSlow")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelMILFAssFrontSlow")
    if levelswitch == False:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelMILFSwitch")

label LevelMILFAssFast:
$ levemilfassslow = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levemilfassfast == False:
    mc "That tight milfy ass deserves a FASTER pounding from my SUPER-FUCKPOLE!"
    $ levemilfassfast = True
play channel2 "images/v031/womansex07.mp3"
scene levelmilfassbackfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitch == False:
    show switch:
        xpos 1750 ypos 1020
call screen levemilfassfast()
screen levemilfassfast():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFAssSlow")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelMILFAssPOVFast")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelMILFAssFrontFast")
    if levelswitch == False:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelMILFSwitch")

label LevelMILFAssPOVSlow:
$ levemilfassfast = False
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
if levemilfassslow == False:
    cm "That's sssoo good [hero]... You're such a sweet super-hero to be fucking your League Captain's ass like that..."
    $ levemilfassslow = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitch:
    show cum:
        xpos 1750 ypos 1020
call screen levemilfassslowpov()
screen levemilfassslowpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFAssPOVFast")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFAssSlow")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFAssFrontSlow")
    if levelswitch:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelMILFCum")

label LevelMILFAssPOVFast:
$ levemilfassslow = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levemilfassfast == False:
    mc "That tight milfy ass deserves a FASTER pounding from my SUPER-FUCKPOLE!"
    $ levemilfassfast = True
play channel2 "images/v031/womansex07.mp3"
scene levelmilfasspovfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
if levelswitch:
    show cum:
        xpos 1750 ypos 1020
call screen levemilfassfastpov()
screen levemilfassfastpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFAssPOVSlow")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFAssFast")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFAssFrontFast")
    if levelswitch:
        button:
            xpos 1750
            ypos 1020
            xysize(150, 60)        
            action Jump ("LevelMILFCum")

label LevelMILFAssFrontSlow:
$ levemilfassfast = False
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
if levemilfassslow == False:
    cm "That's sssoo good [hero]... You're such a sweet super-hero to be fucking your League Captain's ass like that..."
    $ levemilfassslow = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levemilfassslowfront()
screen levemilfassslowfront():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFAssFrontFast")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFAssSlow")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFAssPOVSlow")

label LevelMILFAssFrontFast:
$ levemilfassslow = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levemilfassfast == False:
    mc "That tight milfy ass deserves a FASTER pounding from my SUPER-FUCKPOLE!"
    $ levemilfassfast = True
play channel2 "images/v031/womansex07.mp3"
scene levelmilfassfrontfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levemilfassfastfront()
screen levemilfassfastfront():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFAssFrontSlow")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFAssFast")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFAssPOVFast")

label LevelMILFSwitch:
hide pov
hide assview
hide faster
hide slower
hide front
hide switch
hide cum
mc "Uuuh, I've gotta switch or that ass is going to make me CU-UMMMM!"
lc "Then come and ram that baseball bat inside my hole and dump your homerun load in there!"
$ levelswitch = True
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
jump LevelLaraAssSlow

label LevelMILFCum:
hide pov
hide assview
hide faster
hide slower
hide front
hide switch
hide cum
$ levelswitch = True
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
        jump LevelMILFCumAssSlow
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
        jump LevelLaraCumAssSlow

label LevelLaraCumAssSlow:
$ levelaracumassfast = False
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
if levelaracumassslow == False:
    lc "You're fucking me AGAIN! My ass is taking such a SUPER-POUNDING!"
    $ levelaracumassslow = True
show faster:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
show switch:
    xpos 1750 ypos 1020
call screen levelaracumassslow()
screen levelaracumassslow():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraCumAssFast")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelLaraCumAssPOVSlow")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelLaraCumAssFrontSlow")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelLaraCumSwitch")

label LevelLaraCumAssFast:
$ levelaracumassslow = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levelaracumassfast == False:
    mc "You want some more Lara? You want it HARDER AND FASTER? Here you go!"
    $ levelaracumassfast = True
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
call screen levelaracumassfast()
screen levelaracumassfast():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraCumAssSlow")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelLaraCumAssPOVFast")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelLaraCumAssFrontFast")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelLaraCumSwitch")

label LevelLaraCumAssPOVSlow:
$ levelaracumassfast = False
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
if levelaracumassslow == False:
    lc "You're fucking me AGAIN! My ass is taking such a SUPER-POUNDING!"
    $ levelaracumassslow = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
show cum:
    xpos 1750 ypos 1020
call screen levelaracumassslowpov()
screen levelaracumassslowpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraCumAssPOVFast")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssSlow")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssFrontSlow")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelLaraCumAgain")

label LevelLaraCumAssPOVFast:
$ levelaracumassslow = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levelaracumassfast == False:
    mc "You want some more Lara? You want it HARDER AND FASTER? Here you go!"
    $ levelaracumassfast = True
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
call screen levelaracumassfastpov()
screen levelaracumassfastpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraCumAssPOVSlow")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssFast")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssFrontFast")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelLaraCumAgain")

label LevelLaraCumAssFrontSlow:
$ levelaracumassfast = False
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
if levelaracumassslow == False:
    lc "You're fucking me AGAIN! My ass is taking such a SUPER-POUNDING!"
    $ levelaracumassslow = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levelaracumassslowfront()
screen levelaracumassslowfront():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraCumAssFrontFast")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssSlow")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssPOVSlow")

label LevelLaraCumAssFrontFast:
$ levelaracumassslow = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levelaracumassfast == False:
    mc "You want some more Lara? You want it HARDER AND FASTER? Here you go!"
    $ levelaracumassfast = True
play channel2 "images/sounds/womansex04.mp3" volume 0.75
scene levellaracumassfrontfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levelaracumassfastfront()
screen levelaracumassfastfront():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelLaraCumAssFrontSlow")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssFast")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelLaraCumAssPOVFast")

label LevelLaraCumSwitch:
hide pov
hide assview
hide faster
hide slower
hide front
hide cum
hide switch
$ levelswitch = True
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
jump LevelMILFCumAssSlow

label LevelLaraCumAgain:
$ levelaracumassslow = False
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
        jump LevelLaraCumAssSlow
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
        jump LevelMILFCumAssSlow
    "Call it a night":
        $ renpy.end_replay()
        jump LevelThreesomeEnd

label LevelMILFCumAssSlow:
$ levemilfcumassfast = False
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
if levemilfcumassslow == False:
    cm "I'm CAKED in your slimy splooge and you're STILL pounding me? You're such a SUPER-STUD [name]!"
    $ levemilfcumassslow = True
show faster:
    xpos 50 ypos 500
show pov:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
show switch:
    xpos 1750 ypos 1020
call screen levemilfcumassslow()
screen levemilfcumassslow():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFCumAssFast")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelMILFCumAssPOVSlow")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelMILFCumAssFrontSlow")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelMILFCumSwitch")

label LevelMILFCumAssFast:
$ levemilfcumassslow = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levemilfcumassfast == False:
    mc "I ain't done with your tight ass Captain MILF! Gotta fuck it FASTER!!!"
    $ levemilfcumassfast = True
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
call screen levemilfcumassfast()
screen levemilfcumassfast():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFCumAssSlow")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("LevelMILFCumAssPOVFast")
    button:
        xpos 1700
        ypos 400
        xysize(120, 60)        
        action Jump ("LevelMILFCumAssFrontFast")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelMILFCumSwitch")

label LevelMILFCumAssPOVSlow:
$ levemilfcumassfast = False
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
if levemilfcumassslow == False:
    cm "I'm CAKED in your slimy splooge and you're STILL pounding me? You're such a SUPER-STUD [name]!"
    $ levemilfcumassslow = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show front:
    xpos 1700 ypos 400
show cum:
    xpos 1750 ypos 1020
call screen levemilfcumassslowpov()
screen levemilfcumassslowpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFCumAssPOVFast")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssSlow")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssFrontSlow")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelMILFCumAgain")

label LevelMILFCumAssPOVFast:
$ levemilfcumassslow = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levemilfcumassfast == False:
    mc "I ain't done with your tight ass Captain MILF! Gotta fuck it FASTER!!!"
    $ levemilfcumassfast = True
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
call screen levemilfcumassfastpov()
screen levemilfcumassfastpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFCumAssPOVSlow")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssFast")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssFrontFast")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("LevelMILFCumAgain")

label LevelMILFCumAssFrontSlow:
$ levemilfcumassfast = False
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
if levemilfcumassslow == False:
    cm "I'm CAKED in your slimy splooge and you're STILL pounding me? You're such a SUPER-STUD [name]!"
    $ levemilfcumassslow = True
show faster:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levemilfcumassslowfront()
screen levemilfcumassslowfront():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFCumAssFrontFast")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssSlow")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssPOVSlow")

label LevelMILFCumAssFrontFast:
$ levemilfcumassslow = False
hide slower
hide faster
hide assview
hide pov
hide front
hide switch
hide cum
if levemilfcumassfast == False:
    mc "I ain't done with your tight ass Captain MILF! Gotta fuck it FASTER!!!"
    $ levemilfcumassfast = True
play channel2 "images/v031/womansex07.mp3"
scene levelmilfcumassfrontfastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show assview:
    xpos 1700 ypos 500
show pov:
    xpos 1700 ypos 400
call screen levemilfcumassfastfront()
screen levemilfcumassfastfront():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("LevelMILFCumAssFrontSlow")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssFast")
    button:
        xpos 1700
        ypos 400
        xysize(150, 60)        
        action Jump ("LevelMILFCumAssPOVFast")

label LevelMILFCumSwitch:
hide pov
hide assview
hide faster
hide slower
hide front
hide switch
hide cum
mc "Uuuh, I've gotta switch or that ass is going to make me CU-UMMMM again!"
lc "Then come and ram that baseball bat inside my hole and dump your homerun load in there!"
$ levelswitch = True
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
jump LevelLaraCumAssSlow

label LevelMILFCumAgain:
$ levemilfcumassslow = False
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
        jump LevelMILFCumAssSlow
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
        jump LevelLaraCumAssSlow
    "Call it a night":
        mc "I'll give you a respite. Because I choose to, not because I have to."
        $ renpy.end_replay()
        jump LevelThreesomeEnd
        
label LevelThreesomeEnd:
mc "That's it, time to give it a rest... Until the next SUPER-HERO LEVEL THREE ADVENTURES!"
window hide
play sound "images/sounds/achievement.mp3"
show haremgirllara at posharem
$ renpy.pause(0.5, hard='True')
show haremgirltext at posharemtext
pause
$ laraharem = True
lc "I submit to your will, Harem Master..."
hide haremgirllara
hide haremgirltext
pause
jump Main