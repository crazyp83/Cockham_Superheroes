label WrestlingLevelThree:
hide screen calendar
hide screen statscreenicon
hide screen questscreenicon
stop music
play sound "images/sounds/barfight.mp3" volume 0.5
scene wrestlinglevel01:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
mc "I'm ready when you girls are!"
play music "images/v03/fightmusic.mp3" volume 0.5
scene wrestlinglevel02 with dissolve
if lostlevelthreefight and wonlevelthreefight == False:
    bw "Oh, we're ready, don't you worry. Ready to BEAT THE CRAP out of you [hero]! AGAIN!"
if lostlevelthreefight == False:
    bw "Oh, we're ready, don't you worry. Ready to BEAT THE CRAP out of you [hero]!"
if lostlevelthreefight and wonlevelthreefight == False and mcstrength >= 3:
    hu "He does look... quite strong, Natasha... Even stronger than last time."
if lostlevelthreefight and wonlevelthreefight == False and mcagility >= 3 or mccombat >= 3:
    hu "He does look... quite strong, Natasha... Somehow more than last time..."
if lostlevelthreefight == False:
    hu "He does look... quite strong, Natasha..."
scene wrestlinglevel03:
    subpixel True
    xoffset 0 yoffset -1400 
    linear 8.0 xoffset -50 yoffset 0
with dissolve
bw "Sure, he's got some muscles on him. But SUPER-COMBAT is NOT about muscles. It's about proficiency. And I'm the ULTIMATE COMBAT SUPER-HEROINE!"

scene wrestlinglevel04:
    subpixel True
    xoffset 0 yoffset -1400 
    linear 8.0 xoffset -50 yoffset 0
with dissolve
hu "Well, I'm not very good at Super-Combat..."
bw "But you make it up with pure RAW POWER!"
scene wrestlinglevel05 with dissolve
mc "I AM PURE RAW POWER TOO!"
scene wrestlinglevel02 with dissolve
bw "Well, we'll see about how useful those big muscles of yours truly are in a Super-Combat situation..."
window hide
show fightsign:
    xpos 0.42
    ypos 0.45    
$ renpy.pause(1, hard=True)
play sound "images/sounds/fight.mp3" volume 0.8
scene wrestlinglevel06:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve

if mcstrength <= 2:
    $ img_l = []
    $ l2_l = []
    if mccombat >= 2:
        $ img_l.append("usecombat")
        $ l2_l.append("WrestlingLevelCombat")
    if mcagility >= 2:
        $ img_l.append("useagility")
        $ l2_l.append("WrestlingLevelAgility")
    if img_l:
        call screen usepower(img_l, "WrestlingLevelNoCombat", l2_l) with dissolve

if mcstrength >= 3:
   call screen usepower("usestrength", "WrestlingLevelNoCombat", "WrestlingLevelStrength") with dissolve

label WrestlingLevelNoCombat:
mc "You could have pressed a button, but you didn't. And now I will lose this fight... * sigh *"
jump WrestlingLevelFightLose

label WrestlingLevelStrength:
mc "* Even if this is a COMBAT situation, I will use my newly acquired SUPER-STRENGTH to defeat them!"
$ usedstrength += 1
jump WrestlingLevelFightWin

label WrestlingLevelAgility:
if mcagility >= 3 and usedagility >= 3:
    if usedwreslinglevelagility == False:
        $ usedagility += 1
    $ usedwreslinglevelagility = True
    if lostlevelthreefight == False:
        jump WrestlingLevelFightLose
    jump WrestlingLevelFightWin
jump WrestlingLevelFightLose

label WrestlingLevelCombat:
if mccombat >= 3 and usedcombat >= 3:
    if usedwreslinglevelcombat == False:
        $ usedcombat += 1
    $ usedwreslinglevelcombat = True
    if lostlevelthreefight == False:
        jump WrestlingLevelFightLose    
    jump WrestlingLevelFightWin
jump WrestlingLevelFightLose

label WrestlingLevelFightLose:
scene wrestlinglevellose01 with dissolve
$ lostlevelthreefight = True
play sound "images/sounds/whoosh.mp3"
mc "Wait, where has she gone???"
scene wrestlinglevellose02 with dissolve
play sound "images/sounds/punch.mp3" volume 0.8
bw "Hold him still while I punch his fat nuts!"
mc "Hey, noooo!!!"
scene wrestlinglevellose03 with dissolve
play sound "images/v032/ouch.mp3" volume 0.75
bw "How presumptuous of you to think you could beat us just because you have a massive fucking cock..."
mc "OK, I yield, stop hurting my jewels please!"
stop music
play music "images/sounds/sexy01.mp3" volume 0.5
scene wrestlinglevellose04 with dissolve
play sound "images/sounds/boymoan02.mp3"
bw "Oh, but the LOSER doesn't just get to YIELD..."
hu "Are we... going to have fun with his big stick?"
bw "Yes, we are. LOTS OF FUN!"
scene wrestlinglevellose05 with dissolve
play sound "images/sounds/slap.mp3"
bw "Don't you dare slap the Black Widow in the face with your cock!"
mc "SS...sorry..."
scene wrestlinglevellose06:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
hu "He's already ROCK-HARD..."
play sound "images/sounds/boymoan04.mp3"
bw "And we'll maintain him like that for an EXCRUCIATINGLY long time!"
scene wrestlinglevellose07 with dissolve
play sound "images/sounds/moan02.mp3"
if age >= 20:
    hu "Watching this young giant cock throb is making me so horny..."
if age >= 18 and age <= 19:
    hu "Watching this young giant teen cock throb is making me so horny..."
bw "But you must resist. We have to teach him a Super-Combat LESSON! Let's move his carcass over there to the center of the fighting arena..."

label TestLose:
scene wrestlinglevellose08:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with fade
hu "So what are we going to do with his aching hardon Natasha?"
bw "We are going to make it ACHE even MORE!"

scene wrestlinglevellose09 with dissolve
play sound "images/sounds/boymoan.mp3" volume 0.8
mc "Wh...What do you mean?"
scene wrestlinglevellose09b with dissolve
play sound "images/sounds/boymoan02.mp3"
bw "That WE will control IF and WHEN you can come..."
scene wrestlinglevellose09 with dissolve
bw "And right now..."
scene wrestlinglevellose09b with dissolve
bw "I DON'T WANT YOU TO CUM!"
scene wrestlinglevellose09 with dissolve
play sound "images/sounds/boymoan04.mp3"
bw "You have a problem with that [hero]?"
scene wrestlinglevellose09b with dissolve
play sound "images/sounds/panting.mp3"
mc "I... Please..."
bw "Please what?"
scene wrestlinglevellose09 with dissolve
mc "Please let me cum I beg you!"
scene wrestlinglevellose10 with dissolve
play sound "images/sounds/boymoan05.mp3" volume 0.8
bw "Like that?"
scene wrestlinglevellose11
show wrestlingstain
with dissolve
bw "BUT NO MORE!"
mc "AAAH!!!"
scene wrestlinglevellose12
show wrestlingstain
with dissolve
hu "He's really TRYING to burst."
play sound "images/v032/ouch.mp3" volume 0.6
bw "Press HARD against his spermtube like I'm doing..."
scene wrestlinglevellose11
show wrestlingstain
with dissolve
play sound "images/sounds/panting.mp3"
bw "And that stops the imminent flow and brings unnerving pain to his desperate boyhood... Isn't that right [name]?"
mc "YES! So please release me from this torture! I yielded, I submitted!"
scene wrestlinglevellose09
show wrestlingstain
with dissolve
play sound "images/sounds/boymoan04.mp3"
bw "Sure you did, but that ain't going to help you."
scene wrestlinglevellose09b
show wrestlingstain
with dissolve
bw "Not when I'm IN CONTROL."
scene wrestlinglevellose09
show wrestlingstain
with dissolve
bw "And I am TOTALLY in control of you right now."
scene wrestlinglevellose09b
show wrestlingstain
with dissolve
play sound "images/sounds/boymoan03.mp3" volume 0.8
mc "Uuuh... Please, PLEASE!!!"
bw "Please what? You want to..."
scene wrestlinglevellose13:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/boymoan05.mp3" volume 0.8
bw "..CUM? Like that?"
scene wrestlinglevellose14:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
bw "Now SQUEEZE REAL HARD with me... We have to stop the flow..."
play sound "images/sounds/panting.mp3" volume 0.8
scene wrestlinglevellose15
show wrestlingstain
with dissolve
bw "Mmmh, it must HURT so much... We've RUINED his orgasm..."
mc "UUh..."
scene wrestlinglevellose16 with dissolve
play sound "images/v032/ouch.mp3" volume 0.5
bw "Look at that, he's still TRYING to spurt. But he can't..."
hu "What would happen if I released my grip?"
bw "Try it, nothing will come out, it's too late for him..."
scene wrestlinglevellose17 with dissolve
play sound "images/sounds/boymoan05.mp3" volume 0.6
bw "See?"
hu "Oooh, poor little [hero]..."

scene wrestlingpreamazon01:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/boymoan02.mp3"
hu "He's so very horny, he's drooling thick precum all over my thighs...."
bw "Yes, he's a NASTY boy alright. Who needs to learn a GOOD lesson. Lie on your back [name]!"

scene wrestlingpreamazon02 with dissolve
if age >= 20:
    bw "Time to get that young cock in a warm place... A TIGHT AMAZON PUSSY!"
if age >= 18 and age <= 19:
    bw "Time to get that young cock in a warm place... A TIGHT AMAZON PUSSY!"

scene wrestlinglevelamazonscenestart with dissolve
bw "But make sure your squeeze his spermtube She-Hulk, we don't want him to hava a premature ejaculation again..."
play sound "images/sounds/boymoan03.mp3" volume 0.75
mc "Aaah..."

play channel1 "images/sounds/womansex01.mp3" volume 0.75

label WrestlingLevelAmazonSlow:
$ wrestlinglevelamazonharder = False
hide faster
hide slower
hide front
hide sceneicon
hide harder
hide softer
hide nexticon
scene wrestlinglevelamazonsceneslowvideo with fastdissolve
if wrestlinglevelamazonslow == False:
    bw "Use those strong pussy muscles, She-Hulk. Make sure he stays ROCK-HARD for the whole session..."
    play channel1 "images/sounds/womansex01.mp3" volume 0.75
    $ wrestlinglevelamazonslow = True
    $ wrestlinglevelamazonfast = False

show harder:
    xpos 1700 ypos 700    
show faster:
    xpos 1700 ypos 500     
show front:
    xpos 50 ypos 500     
call screen wrestlinglevelamazonslow()
screen wrestlinglevelamazonslow():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelAmazonFast")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonHarderSlow")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonCloseSlow")

label WrestlingLevelAmazonFast:
$ wrestlinglevelamazonharder = False
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide front
hide sceneicon
window hide
scene wrestlinglevelamazonscenefastvideo with fastdissolve
if wrestlinglevelamazonfast == False:
    play sound "images/sounds/boymoan04.mp3"
    mc "Oooh, you're squeezing me so tight!!!"
    $ wrestlinglevelamazonfast = True
show harder:
    xpos 1700 ypos 700    
show slower:
    xpos 1700 ypos 500     
show front:
    xpos 50 ypos 500     
call screen wrestlinglevelamazonfast()
screen wrestlinglevelamazonfast():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelAmazonSlow")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonHarderFast")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonCloseFast")

label WrestlingLevelAmazonCloseSlow:
$ wrestlinglevelamazonharder = False
hide faster
hide slower
hide front
hide sceneicon
hide harder
hide softer
hide nexticon
window hide
scene wrestlinglevelamazoncloseslowvideo with fastdissolve
if wrestlinglevelamazonslow == False:
    bw "Use those strong pussy muscles, She-Hulk. Make sure he stays ROCK-HARD for the whole session..."
    play channel1 "images/sounds/womansex01.mp3" volume 0.75
    $ wrestlinglevelamazonslow = True
    $ wrestlinglevelamazonfast = False

show harder:
    xpos 1700 ypos 700    
show faster:
    xpos 1700 ypos 500     
show sceneicon:
    xpos 50 ypos 500     
call screen wrestlinglevelamazonslowpov()
screen wrestlinglevelamazonslowpov():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelAmazonCloseFast")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonHarderCloseSlow")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonSlow")

label WrestlingLevelAmazonCloseFast:
$ wrestlinglevelamazonharder = False
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide front
hide sceneicon
window hide
scene wrestlinglevelamazonclosefastvideo with fastdissolve
if wrestlinglevelamazonfast == False:
    play sound "images/sounds/boymoan04.mp3"
    mc "Oooh, you're squeezing me so tight!!!"
    $ wrestlinglevelamazonfast = True
show harder:
    xpos 1700 ypos 700    
show slower:
    xpos 1700 ypos 500     
show sceneicon:
    xpos 50 ypos 500     
call screen wrestlinglevelamazonfastpov()
screen wrestlinglevelamazonfastpov():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelAmazonCloseSlow")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonHarderCloseFast")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonFast")

label WrestlingLevelAmazonHarderSlow:
if wrestlinglevelamazonharder == False:
    bw "Pound his groin faster, make him REGRET his defeat!"
    play channel1 "images/sounds/womansex02.mp3" volume 0.75
    $ wrestlinglevelamazonharder = True        
window hide
scene wrestlinglevelamazonhardsceneslowvideo with fastdissolve
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide front
hide sceneicon
with dissolve
show nexticon:
    xpos 1750 ypos 1020    
show softer:
    xpos 1700 ypos 300    
show faster:
    xpos 1700 ypos 500     
show front:
    xpos 50 ypos 500     
call screen wrestlinglevelamazonharderslow()
screen wrestlinglevelamazonharderslow():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelAmazonHarderFast")
    button:
        xpos 1700
        ypos 300
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonSlow")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonHarderCloseSlow")
    button:
        xpos 1750
        ypos 1020
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonCum")

label WrestlingLevelAmazonHarderFast:
if wrestlinglevelamazonharder == False:
    bw "Pound his groin faster, make him REGRET his defeat!"
    play channel1 "images/sounds/womansex02.mp3" volume 0.75
    $ wrestlinglevelamazonharder = True        
window hide
scene wrestlinglevelamazonhardscenefastvideo with fastdissolve
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide front
hide sceneicon
with dissolve
window hide
show nexticon:
    xpos 1750 ypos 1020    
show softer:
    xpos 1700 ypos 300    
show slower:
    xpos 1700 ypos 500     
show front:
    xpos 50 ypos 500     
call screen wrestlinglevelamazonharderfast()
screen wrestlinglevelamazonharderfast():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelAmazonHarderSlow")
    button:
        xpos 1700
        ypos 300
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonFast")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonHarderCloseFast")
    button:
        xpos 1750
        ypos 1020
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonCum")

label WrestlingLevelAmazonHarderCloseSlow:
if wrestlinglevelamazonharder == False:
    bw "Pound his groin faster, make him REGRET his defeat!"
    play channel1 "images/sounds/womansex02.mp3" volume 0.75
    $ wrestlinglevelamazonharder = True        
window hide
scene wrestlinglevelamazonhardcloseslowvideo with fastdissolve
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide front
hide sceneicon
with dissolve
show nexticon:
    xpos 1750 ypos 1020    
show softer:
    xpos 1700 ypos 300    
show faster:
    xpos 1700 ypos 500     
show sceneicon:
    xpos 50 ypos 500     
call screen wrestlinglevelamazonharderpovslow()
screen wrestlinglevelamazonharderpovslow():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelAmazonHarderCloseFast")
    button:
        xpos 1700
        ypos 300
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonCloseSlow")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonHarderSlow")
    button:
        xpos 1750
        ypos 1020
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonCum")

label WrestlingLevelAmazonHarderCloseFast:
if wrestlinglevelamazonharder == False:
    bw "Pound his groin faster, make him REGRET his defeat!"
    play channel1 "images/sounds/womansex02.mp3" volume 0.75
    $ wrestlinglevelamazonharder = True        
window hide
scene wrestlinglevelamazonhardclosefastvideo with fastdissolve
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide front
hide sceneicon
with dissolve
window hide
show nexticon:
    xpos 1750 ypos 1020    
show softer:
    xpos 1700 ypos 300    
show slower:
    xpos 1700 ypos 500     
show sceneicon:
    xpos 50 ypos 500     
call screen wrestlinglevelamazonharderpovfast()
screen wrestlinglevelamazonharderpovfast():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelAmazonHarderCloseSlow")
    button:
        xpos 1700
        ypos 300
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonCloseFast")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonHarderFast")
    button:
        xpos 1750
        ypos 1020
        xysize(120, 60)        
        action Jump ("WrestlingLevelAmazonCum")

label WrestlingLevelAmazonCum:
hide faster
hide slower
hide front
hide softer
hide harder
hide sceneicon
hide nexticon
bw "Is he about to blow?"
hu "I'm not sure but I'll make him cum with a vice-like grip on his shaft!!!"
stop channel1
play channel1 "images/v031/boyorgasm02.mp3" volume 0.5
scene wrestlinglevelamazoncum01 with dissolve
mc "Nnnooo, AAAAH!!!"
window hide
with fastflash
play sound "images/sounds/splooge02.mp3" volume 0.8
bw "Nice, his cock is being squeezed by your Super-Strong pussy muscles!"
scene wrestlinglevelamazoncum02 with dissolve
play sound "images/sounds/slap.mp3" volume 0.8
hu "And now..."
window hide
with vpunch
mc "UUUHHH!!!!"
scene wrestlinglevelamazoncum03:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/splooge01.mp3" volume 0.8
bw "He's cumming so much. You're DRAINING him!"
window hide
with fastflash
mc "AAAH!!!"
scene wrestlinglevelamazoncum04 with dissolve
play sound "images/sounds/splooge01.mp3" volume 0.8
bw "Keep squeezing the ball-batter out of his fat nuts She-Hulk!"
window hide
with vpunch
play sound "images/sounds/splooge02.mp3" volume 0.8
hu "Ooh, I just felt a really HUGE spurt there..."
scene wrestlinglevelamazoncum05 with dissolve
play sound "images/sounds/splooge01.mp3" volume 0.8
bw "And now it's splashing out all over the place! * lick *"
window hide
with fastflash
play sound "images/sounds/lick01.ogg" volume 0.8
mc "Stt... Stop... I can't..."
scene wrestlinglevelamazoncum06:
    subpixel True
    xpos 0.0
    linear 5.0 xpos -0.1    
with dissolve
play sound "images/v041/plop.mp3" volume 0.8
hu "But I want MORE! GIVE SHE-HULK ALL YOUR SEED!!!"
window hide
with hpunch
play sound "images/sounds/splooge02.mp3" volume 0.8
mc "UUUUH!!!"
window hide
with vpunch
play sound "images/sounds/slurp.mp3" volume 0.8
bw "He's in his final throes..."
scene wrestlinglevelamazoncum07:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
stop channel1
play sound "images/sounds/panting.mp3"
hu "Did I do good Natasha?"
bw "For sure. He's totally spent. His Super-Cock has been totally defeated."
$ renpy.end_replay()
jump Main

label WrestlingLevelFightWin:
scene wrestlinglevelwin01:
    subpixel True
    xpos 0.0
    linear 5.0 xpos -0.1    
with dissolve
play sound "images/sounds/punch.mp3" volume 0.6
mc "I am UNBEATABLE now!"
scene wrestlinglevelwin02 with dissolve
play sound "images/sounds/punch.mp3" volume 0.6
mc "I can even beat She-Hulk!"
scene wrestlinglevelwin03 with dissolve
play sound "images/sounds/mangrunt01.mp3" volume 0.8
mc "RHAAA! SUPER-COMBAT RAGE!"
scene wrestlinglevelwin04 with dissolve
hu "Please, stop hurting me! I didn't know I could even get hurt, I don't like it!"
mc "Then stop fighting me and SUBMIT!"
bw "No, NEVER SUBMIT!"
scene wrestlinglevelwin05 with dissolve
mc "You thought you could defeat me Natasha, but I am your HAREM MASTER, and harem slaves are meant to SUBMIT to their Master!"
play sound "images/sounds/womangroan.mp3" volume 0.5
bw "Nooo, never!"
scene wrestlinglevelwin06 with dissolve
mc "What did you say? I must have heard \"yes\" but it almost sounded like \"no\". Surely, I misheard, right?"
stop music
play music "images/sounds/sexy06.mp3" volume 0.5
play sound "images/sounds/moan03.mp3" volume 0.8
bw "I... I submit, Master..."
if mccombat <= 2:
    call CombatPlus
mc "Good, now crawl over here on your knees She-Hulk! Your Harem Master requires some assistance! After I rip those gym pants off the Black Widow!"
play sound "images/sounds/ripping.mp3" volume 0.75

label GymHaremThreesomeLevelThree:
scene wrestlinglevelwin07:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
hu "But... Why did you get her naked like that, Master [name]?"
mc "What do you think? She deserves some punishment for daring to question my superior SUPER-POWERS! So get my cock HARD for her!"
scene wrestlinglevelwin08 with dissolve
hu "Wait, it's not hard yet and it's already THIS BIG???"
mc "But it's getting there FAST, so hurry up and pull my combat shorts down!"
scene wrestlinglevelwin09 with dissolve
hu "I can feel it, it's growing with each heartbeat..."
mc "And my heart is beating super-fast right now!"
scene wrestlinglevelwin10 with dissolve
mc "Quick, it needs some fresh air!"
scene wrestlinglevelwin11:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/wow.mp3" volume 0.8
hu "Wow, it's already as big as a BASEBALL BAT!"

scene wrestlinglevelwin12:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/moan02.mp3"
bw "No, I... can't take a cock this big... Please..."
mc "You can and you will. Like a good little harem sex slave."

scene wrestlinglevelwin13 with dissolve
hu "It's just GIGANTIC! Even my huge hands can't get around it!"
mc "Feel its awesome POWER and start prepping it for the incoming PUSSY DESTRUCTION of the Black Widow!"
scene wrestlingleveljerkscenestart with dissolve
hu "But how Master?"
bw "Jerk it and make it spew its load, it's my only chance of getting out of this nightmare!"
play channel1 "images/sounds/wetmassage.mp3"
play channel2 "images/sounds/boymoan04.mp3"

label WrestlingLevelJerkSlow:
$ wrestlingleveljerkfast = False
hide slower
hide faster
hide nexticon
hide sceneicon
hide closer
scene wrestlingleveljerksceneslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show faster:
    xpos 50 ypos 500
show closer:
    xpos 1700 ypos 500
call screen wrestlingleveljerkslow()
screen wrestlingleveljerkslow():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("WrestlingLevelJerkFast")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelJerkPOVSlow")

label WrestlingLevelJerkFast:
hide slower
hide faster
hide nexticon
hide sceneicon
hide closer
if wrestlingleveljerkfast == False:
    bw "You've got to do it faster, it's not doing anything!"
    $ wrestlingleveljerkfast = True
scene wrestlingleveljerkscenefastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show nexticon:
    xpos 1750 ypos 1020
show closer:
    xpos 1700 ypos 500
call screen wrestlingleveljerkfast()
screen wrestlingleveljerkfast():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("WrestlingLevelJerkSlow")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelJerkPOVFast")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("WrestlingLevelJerkEnd")

label WrestlingLevelJerkPOVSlow:
$ wrestlingleveljerkfast = False
hide slower
hide faster
hide nexticon
hide sceneicon
hide closer
scene wrestlingleveljerkcloseslowvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show faster:
    xpos 50 ypos 500
show sceneicon:
    xpos 1700 ypos 500
call screen wrestlingleveljerkslowpov()
screen wrestlingleveljerkslowpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("WrestlingLevelJerkPOVFast")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("WrestlingLevelJerkSlow")

label WrestlingLevelJerkPOVFast:
hide slower
hide faster
hide nexticon
hide sceneicon
hide closer
if wrestlingleveljerkfast == False:
    bw "You've got to do it faster, it's not doing anything!"
    $ wrestlingleveljerkfast = True
scene wrestlingleveljerkclosefastvideo with fastdissolve
$ renpy.pause(1.0, hard='True')
show slower:
    xpos 50 ypos 500
show nexticon:
    xpos 1750 ypos 1020
show sceneicon:
    xpos 1700 ypos 500
call screen wrestlingleveljerkfastpov()
screen wrestlingleveljerkfastpov():
    modal True
    button:
        xpos 50
        ypos 500
        xysize(200, 60)        
        action Jump ("WrestlingLevelJerkPOVSlow")
    button:
        xpos 1700
        ypos 500
        xysize(150, 60)        
        action Jump ("WrestlingLevelJerkFast")
    button:
        xpos 1750
        ypos 1020
        xysize(150, 60)        
        action Jump ("WrestlingLevelJerkEnd")

label WrestlingLevelJerkEnd:
hide nexticon
hide closer
hide sceneicon
hide faster
hide slower
hu "I think it's working, I can feel his giant manhood throbb..."
scene wrestlingleveljerkcum01 with dissolve
stop channel1
stop channel2
play sound "images/sounds/boymoan03.mp3"
hu "...BBING!!!"
window hide
with fastflash
mc "AAAH!!!"
scene wrestlingleveljerkcum02 with dissolve
play sound "images/sounds/boymoan05.mp3" volume 0.75
mc "GODAM, NUTTING NON-STOP!!!"
window hide
with hpunch
bw "YES! Make him cum as much as possible, EMPTY HIM!"
scene wrestlingleveljerkcum03:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/boymoan03.mp3"
hu "I'm trying, but his rod is jumping out of my hands!"
window hide
with fastflash
play sound "images/sounds/boymoan04.mp3"
mc "RHAAA! Just a few more shots!"
window hide
with vpunch
bw "He seems to be emptying himself by releasing MASSIVE SHOTS OF BOYSPUNK... What a relief..."
scene wrestlingleveljerkcum04 with dissolve
play sound "images/sounds/panting.mp3"
mc "You were hoping I would get soft after just a little load, Natasha?"
bw "A LITTLE LOAD???"
scene wrestlingleveljerkcum05:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/moan02.mp3"
hu "But I'm completely covered in your filthy splooge..."
mc "It ain't that filthy. I think you look cute like that."
scene wrestlingleveljerkcum06 with dissolve
play sound "images/sounds/moan03.mp3"
hu "Thank you Harem Master..."
mc "Now it's time to put my STILL HARD battering ram where it belongs. Inside the black Widow's fuckhole!"
scene wrestlingleveljerkcum07 with dissolve
play sound "images/sounds/moan04.ogg" volume 0.8
bw "No, please..."
mc "Don't fight it, open up and it will hurt less..."
scene wrestlingleveljerkcum08 with dissolve
play sound "images/v041/plop.mp3"
mc "There you go..."
scene wrestlingleveljerkcum09:
    subpixel True
    xpos 0.0
    linear 5.0 xpos -0.1    
with dissolve
mc "And now lick it clean..."
play sound "images/sounds/lick02.mp3"
bw "Uuuh, It's stretching me so much already..."
scene wrestlinglevelwidowscenestart with dissolve
mc "Well, let's STRETCH it some MORE!"

play channel1 "images/sounds/wetmassage.mp3"

label WrestlingLevelWidowSlow:
$ wrestlinglevelwidowharder = False
hide faster
hide slower
hide closer
hide sceneicon
hide harder
hide softer
hide nexticon
scene wrestlinglevelwidowsceneslowvideo with fastdissolve
if wrestlinglevelwidowslow == False:
    play channel2 "images/sounds/boymoan02.mp3"
    bw "Don't go too fast, let me get used to the immense size of that ramrod..."
    $ wrestlinglevelwidowslow = True
    $ wrestlinglevelwidowfast = False

show harder:
    xpos 1700 ypos 700    
show faster:
    xpos 1700 ypos 500     
show closer:
    xpos 50 ypos 500     
call screen wrestlinglevelwidowslow()
screen wrestlinglevelwidowslow():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelWidowFast")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowHarderSlow")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowCloseSlow")

label WrestlingLevelWidowFast:
$ wrestlinglevelwidowharder = False
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide closer
hide sceneicon
window hide
scene wrestlinglevelwidowscenefastvideo with fastdissolve
if wrestlinglevelwidowfast == False:
    play channel2 "images/sounds/boymoan02.mp3"
    if age >= 20:
        bw "Oooh, be careful with that massive log please!"
    if age >= 18 and age <= 19:
        bw "Oooh, be careful with that massive teen log please!"
    $ wrestlinglevelwidowfast = True
show harder:
    xpos 1700 ypos 700    
show slower:
    xpos 1700 ypos 500     
show closer:
    xpos 50 ypos 500     
call screen wrestlinglevelwidowfast()
screen wrestlinglevelwidowfast():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelWidowSlow")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowHarderFast")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowCloseFast")

label WrestlingLevelWidowCloseSlow:
$ wrestlinglevelwidowharder = False
hide faster
hide slower
hide closer
hide sceneicon
hide harder
hide softer
hide nexticon
window hide
scene wrestlinglevelwidowcloseslowvideo with fastdissolve
if wrestlinglevelwidowslow == False:
    play channel2 "images/sounds/boymoan02.mp3"
    bw "Don't go too fast, let me get used to the immense size of that ramrod..."
    $ wrestlinglevelwidowslow = True
    $ wrestlinglevelwidowfast = False

show harder:
    xpos 1700 ypos 700    
show faster:
    xpos 1700 ypos 500     
show sceneicon:
    xpos 50 ypos 500     
call screen wrestlinglevelwidowslowpov()
screen wrestlinglevelwidowslowpov():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelWidowCloseFast")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowHarderCloseSlow")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowSlow")

label WrestlingLevelWidowCloseFast:
$ wrestlinglevelwidowharder = False
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide closer
hide sceneicon
window hide
scene wrestlinglevelwidowclosefastvideo with fastdissolve
if wrestlinglevelwidowfast == False:
    play channel2 "images/sounds/boymoan02.mp3"
    if age >= 20:
        bw "Oooh, be careful with that massive log please!"
    if age >= 18 and age <= 19:
        bw "Oooh, be careful with that massive teen log please!"
    $ wrestlinglevelwidowfast = True
show harder:
    xpos 1700 ypos 700    
show slower:
    xpos 1700 ypos 500     
show sceneicon:
    xpos 50 ypos 500     
call screen wrestlinglevelwidowfastpov()
screen wrestlinglevelwidowfastpov():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelWidowCloseSlow")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowHarderCloseFast")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowFast")

label WrestlingLevelWidowHarderSlow:
if wrestlinglevelwidowharder == False:
    mc "I've stretched you enough Black Widow. Now I'm going to POUND YOU!"
    play channel2 "images/sounds/womansex04.mp3" volume 0.5
    $ wrestlinglevelwidowharder = True        
window hide
scene wrestlinglevelwidowhardslowvideo with fastdissolve
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide closer
hide sceneicon
with dissolve
show nexticon:
    xpos 1750 ypos 1020    
show softer:
    xpos 1700 ypos 300    
show faster:
    xpos 1700 ypos 500     
show closer:
    xpos 50 ypos 500     
call screen wrestlinglevelwidowharderslow()
screen wrestlinglevelwidowharderslow():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelWidowHarderFast")
    button:
        xpos 1700
        ypos 300
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowSlow")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowHarderCloseSlow")
    button:
        xpos 1750
        ypos 1020
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowCum")

label WrestlingLevelWidowHarderFast:
if wrestlinglevelwidowharder == False:
    mc "I've stretched you enough Black Widow. Now I'm going to POUND YOU!"
    play channel2 "images/sounds/womansex04.mp3" volume 0.5
    $ wrestlinglevelwidowharder = True        
window hide
scene wrestlinglevelwidowhardfastvideo with fastdissolve
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide closer
hide sceneicon
with dissolve
window hide
show nexticon:
    xpos 1750 ypos 1020    
show softer:
    xpos 1700 ypos 300    
show slower:
    xpos 1700 ypos 500     
show closer:
    xpos 50 ypos 500     
call screen wrestlinglevelwidowharderfast()
screen wrestlinglevelwidowharderfast():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelWidowHarderSlow")
    button:
        xpos 1700
        ypos 300
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowFast")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowHarderCloseFast")
    button:
        xpos 1750
        ypos 1020
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowCum")

label WrestlingLevelWidowHarderCloseSlow:
if wrestlinglevelwidowharder == False:
    mc "I've stretched you enough Black Widow. Now I'm going to POUND YOU!"
    play channel2 "images/sounds/womansex04.mp3" volume 0.5
    $ wrestlinglevelwidowharder = True        
window hide
scene wrestlinglevelwidowhardcloseslowvideo with fastdissolve
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide closer
hide sceneicon
with dissolve
show nexticon:
    xpos 1750 ypos 1020    
show softer:
    xpos 1700 ypos 300    
show faster:
    xpos 1700 ypos 500     
show sceneicon:
    xpos 50 ypos 500     
call screen wrestlinglevelwidowharderpovslow()
screen wrestlinglevelwidowharderpovslow():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelWidowHarderCloseFast")
    button:
        xpos 1700
        ypos 300
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowCloseSlow")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowHarderSlow")
    button:
        xpos 1750
        ypos 1020
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowCum")

label WrestlingLevelWidowHarderCloseFast:
if wrestlinglevelwidowharder == False:
    mc "I've stretched you enough Black Widow. Now I'm going to POUND YOU!"
    play channel2 "images/sounds/womansex04.mp3" volume 0.5
    $ wrestlinglevelwidowharder = True        
window hide
scene wrestlinglevelwidowhardclosefastvideo with fastdissolve
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide closer
hide sceneicon
with dissolve
window hide
show nexticon:
    xpos 1750 ypos 1020    
show softer:
    xpos 1700 ypos 300    
show slower:
    xpos 1700 ypos 500     
show sceneicon:
    xpos 50 ypos 500     
call screen wrestlinglevelwidowharderpovfast()
screen wrestlinglevelwidowharderpovfast():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelWidowHarderCloseSlow")
    button:
        xpos 1700
        ypos 300
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowCloseFast")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowHarderFast")
    button:
        xpos 1750
        ypos 1020
        xysize(120, 60)        
        action Jump ("WrestlingLevelWidowCum")

label WrestlingLevelWidowCum:
hide faster
hide slower
hide closer
hide softer
hide harder
hide sceneicon
hide nexticon
if age >= 20:
    bw "I've taken your massive level three gigacock and I submitted, so please cum now, I beg you [hero]!"
if age >= 18 and age <= 19:
    bw "I've taken your massive level three teen gigacock and I submitted, so please cum now, I beg you [hero]!"

scene wrestlinglevelwidowfuckcum01:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
mc "You're tired of the pounding already?"
hu "I'll help him get there... by warming up his giant boulders..."
play channel2 "images/v031/boyorgasm02.mp3" volume 0.8
mc "Oh God, that's gonna make me..."
scene wrestlinglevelwidowfuckcum02 with dissolve
mc "...CUM!!!"
window hide
with fastflash
play sound "images/sounds/splooge03.mp3" volume 0.75
hu "It worked!"
scene wrestlinglevelwidowfuckcum03 with dissolve
play sound "images/sounds/moan06.ogg" volume 0.5
bw "TOO DEEP! AAAH!!!"
window hide
with vpunch
play sound "images/sounds/splooge02.mp3"
mc "RHAAA!!!"
scene wrestlinglevelwidowfuckcum04:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/moan04.ogg" volume 0.5
hu "His nutsauce is splashing all over the place!"
window hide
with fastflash
play sound "images/sounds/splooge01.mp3"
mc "That's cos I'm cumming so MUU-UUU-CH!!!"
scene wrestlinglevelwidowfuckcum05 with dissolve
play sound "images/sounds/moan05.mp3" volume 0.5
hu "Mmmh, and it tastes so nice..."
window hide
with hpunch
play sound "images/sounds/splooge02.mp3"
bw "Master is DESTROYING my insides!!! Remove it I beg you!!!"
scene wrestlinglevelwidowfuckcum06 with dissolve
play sound "images/sounds/splooge01.mp3"
hu "She-Hulk will help you Natasha, you are her friend!"
window hide
with fastflash
play sound "images/sounds/moan05.mp3" volume 0.75
bw "Hurry up please!"
scene wrestlinglevelwidowfuckcum07:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/splooge02.mp3" volume 0.75
play channel1 "images/sounds/blow02.mp3"
mc "From one hole to another, not gonna stop me from..."
scene wrestlinglevelwidowfuckcum08:
    subpixel True
    xpos 0.0
    linear 5.0 xpos -0.1    
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/moan05.mp3" volume 0.5
mc "NUTTING SOME MORE!"
window hide
with fastflash
play sound "images/sounds/splooge02.mp3" volume 0.75
mc "AND MOOOOORE!!!"
scene wrestlinglevelwidowfuckcum09:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/splooge01.mp3" volume 0.75
bw "You truly are a CUM MACHINE [hero]...I'm so bloated... And you gave us both enough cum to last a week..."
mc "Who said I was done?"
stop channel1

scene wrestlinglevelwidowfuckcum07:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/splooge01.mp3"
bw "But you came so MUCH!!!"
play sound "images/v061/blowgulp.mp3"
if age >= 20:
    mc "Get cleaned up, you both are filthy. While I prep my dong for another MIGHTY LOAD!!!"
if age >= 18 and age <= 19:
    mc "Get cleaned up, you both are filthy. While I prep my dong for another MIGHTY TEENAGE LOAD!!!"

scene wrestlingprethreesome01 with fade
hu "Are you alright Natasha?"
play sound "images/sounds/moan02.mp3"
bw "Uuuuh... He battered me so HARD... But it felt so good at the same time..."
mc "Of course it did, I have a SUPER-COCK. Now show me something sexy to keep me hard again, girls..."
scene wrestlingprethreesome02:
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/kiss.mp3"
mc "Mmh, yeah, that's nice and SEXY!"
scene wrestlingprethreesome03 with dissolve
play sound "images/sounds/lick02.mp3"
bw "Let me clean all that dried scum off your chest for you, Jennifer..."
if hulkname == False:
    mc "What, She-Hulk has a name??? Why did no one ever bother to tell me?"
scene wrestlingprethreesome04 with dissolve
if hulkname:
    mc "Yeah, that's nice... My cum really sticks out nicely on green skin."
if hulkname == False:
    hu "You never asked. You just assumed I was nameless because I'm a big green muscle monster."
    mc "Oh yeah, that's probably why. But now you're MY green muscle monster girl. Jennifer."
$ hulkname = True
scene wrestlingprethreesome05 with dissolve
mc "I'm ROCK-HARD again. So lie back, Jennifer and get ready to be IMPALED by THIS!"
play sound "images/sounds/wow.mp3"
hu "Wow!"
scene wrestlingprethreesome06 with dissolve
mc "There, let me nudge my cock in your..."
scene wrestlinglevelhulkscenestart with dissolve
play sound "images/sounds/moan03.mp3"
bw "It went in much more easily than for me. Then again, she's twice my size."
mc "But she won't feel half the PAIN!"
play channel1 "images/sounds/womansex04.mp3" volume 0.75

label WrestlingLevelHulkSlow:
$ wrestlinglevelhulkharder = False
hide faster
hide slower
hide backicon
hide sceneicon
hide harder
hide softer
hide nexticon
scene wrestlinglevelhulksceneslowvideo with fastdissolve
if wrestlinglevelhulkslow == False:
    hu "AAAH!!! It's so big!!!"
    mc "Really, but I'm going slow and easy right now."
    $ wrestlinglevelhulkslow = True
    $ wrestlinglevelhulkfast = False

show backicon:
    xpos 1700 ypos 700    
show faster:
    xpos 1700 ypos 500     
show pov:
    xpos 1700 ypos 300
call screen wrestlinglevelhulkslow()
screen wrestlinglevelhulkslow():
    modal True
    button:
        xpos 1700
        ypos 300
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkPovSlow")
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkFast")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkBackSlow")

label WrestlingLevelHulkFast:
$ wrestlinglevelhulkharder = False
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide pov
hide backicon
hide sceneicon
window hide
scene wrestlinglevelhulkscenefastvideo with fastdissolve
if wrestlinglevelhulkfast == False:
    hu "Sssoo, sooo HUGE!!!!"
    $ wrestlinglevelhulkfast = True
show backicon:
    xpos 1700 ypos 700    
show slower:
    xpos 1700 ypos 500     
show pov:
    xpos 1700 ypos 300
show harder:
    xpos 50 ypos 500     
call screen wrestlinglevelhulkfast()
screen wrestlinglevelhulkfast():
    modal True
    button:
        xpos 1700
        ypos 300
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkPovFast")
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkSlow")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkBackFast")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkHarderStart")

label WrestlingLevelHulkPovSlow:
$ wrestlinglevelhulkharder = False
hide faster
hide slower
hide pov
hide backicon
hide sceneicon
hide harder
hide softer
hide nexticon
window hide
scene wrestlinglevelhulkpovslowvideo with fastdissolve
if wrestlinglevelhulkslow == False:
    hu "AAAH!!! It's so big!!!"
    mc "Really, but I'm going slow and easy right now."
    $ wrestlinglevelhulkslow = True
    $ wrestlinglevelhulkfast = False

show backicon:
    xpos 1700 ypos 700    
show sceneicon:
    xpos 1700 ypos 300    
show faster:
    xpos 1700 ypos 500     
call screen wrestlinglevelhulkslowpov()
screen wrestlinglevelhulkslowpov():
    modal True
    button:
        xpos 1700
        ypos 300
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkSlow")
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkPovFast")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkBackSlow")

label WrestlingLevelHulkPovFast:
$ wrestlinglevelhulkharder = False
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide pov
hide backicon
hide sceneicon
window hide
scene wrestlinglevelhulkpovfastvideo with fastdissolve
if wrestlinglevelhulkfast == False:
    hu "Sssoo, sooo HUGE!!!!"
    $ wrestlinglevelhulkfast = True
show backicon:
    xpos 1700 ypos 700    
show sceneicon:
    xpos 1700 ypos 300    
show slower:
    xpos 1700 ypos 500     
show harder:
    xpos 50 ypos 500     
call screen wrestlinglevelhulkfastpov()
screen wrestlinglevelhulkfastpov():
    modal True
    button:
        xpos 1700
        ypos 300
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkFast")
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkPovSlow")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkBackFast")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkHarderStart")

label WrestlingLevelHulkBackSlow:
$ wrestlinglevelhulkharder = False
hide faster
hide slower
hide pov
hide backicon
hide sceneicon
hide harder
hide softer
hide nexticon
window hide
scene wrestlinglevelhulkbackslowvideo with fastdissolve
if wrestlinglevelhulkslow == False:
    hu "AAAH!!! It's so Big!!!"
    mc "Really, but I'm going slow and easy right now."
    $ wrestlinglevelhulkslow = True
    $ wrestlinglevelhulkfast = False

show sceneicon:
    xpos 1700 ypos 300
show pov:
    xpos 1700 ypos 700    
show faster:
    xpos 1700 ypos 500     
call screen wrestlinglevelhulkslowback()
screen wrestlinglevelhulkslowback():
    modal True
    button:
        xpos 1700
        ypos 300
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkSlow")
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkBackFast")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkPovSlow")

label WrestlingLevelHulkBackFast:
$ wrestlinglevelhulkharder = False
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide pov
hide backicon
hide sceneicon
window hide
scene wrestlinglevelhulkbackfastvideo with fastdissolve
if wrestlinglevelhulkfast == False:
    hu "Sssoo, sooo HUGE!!!!"
    $ wrestlinglevelhulkfast = True
show sceneicon:
    xpos 1700 ypos 300
show pov:
    xpos 1700 ypos 700    
show slower:
    xpos 1700 ypos 500     
show harder:
    xpos 50 ypos 500     
call screen wrestlinglevelhulkfastback()
screen wrestlinglevelhulkfastback():
    modal True
    button:
        xpos 1700
        ypos 300
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkFast")
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkBackSlow")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkPovFast")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkHarderStart")
    
label WrestlingLevelHulkHarderStart:
label WrestlingLevelHulkHarderSlow:
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide pov
hide backicon
hide sceneicon
with dissolve
if wrestlinglevelhulkharder == False:
    mc "Time for some proper MONSTER POUNDING!!!"
    hu "OOoh!!! Master!!!"
    $ wrestlinglevelhulkharder = True        
window hide
scene wrestlinglevelhulkhardsceneslowvideo with fastdissolve

show nexticon:
    xpos 1750 ypos 1020    
show backicon:
    xpos 1700 ypos 300    
show faster:
    xpos 1700 ypos 500     
show pov:
    xpos 1700 ypos 700     
show softer:
    xpos 50 ypos 500     
call screen wrestlinglevelhulkharderslow()
screen wrestlinglevelhulkharderslow():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkHarderFast")
    button:
        xpos 1700
        ypos 300
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkHarderBackSlow")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkHarderPovSlow")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkSlow")
    button:
        xpos 1750
        ypos 1020
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkCum")

label WrestlingLevelHulkHarderFast:

scene wrestlinglevelhulkhardscenefastvideo with fastdissolve
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide pov
hide backicon
hide sceneicon
with dissolve
window hide
show nexticon:
    xpos 1750 ypos 1020    
show backicon:
    xpos 1700 ypos 300    
show slower:
    xpos 1700 ypos 500     
show pov:
    xpos 1700 ypos 700     
show softer:
    xpos 50 ypos 500     
call screen wrestlinglevelhulkharderfast()
screen wrestlinglevelhulkharderfast():
    modal True
    button:
        xpos 1700
        ypos 500
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkHarderSlow")
    button:
        xpos 1700
        ypos 300
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkHarderBackFast")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkHarderPovFast")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkFast")
    button:
        xpos 1750
        ypos 1020
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkCum")

label WrestlingLevelHulkHarderPovSlow:
if wrestlinglevelhulkharder == False:
    mc "I've stretched you enough Black Hulk. Now I'm going to POUND YOU!"
    $ wrestlinglevelhulkharder = True        
window hide
scene wrestlinglevelhulkhardpovslowvideo with fastdissolve
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide pov
hide backicon
hide sceneicon
with dissolve
show nexticon:
    xpos 1750 ypos 1020    
show backicon:
    xpos 1700 ypos 300    
show sceneicon:
    xpos 1700 ypos 700    
show faster:
    xpos 1700 ypos 500     
show softer:
    xpos 50 ypos 500     

call screen wrestlinglevelhulkharderpovslow()
screen wrestlinglevelhulkharderpovslow():
    modal True
    button:
        xpos 1700
        ypos 300
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkHarderBackSlow")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkHarderPovFast")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkHarderSlow")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkPovSlow")
    button:
        xpos 1750
        ypos 1020
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkCum")

label WrestlingLevelHulkHarderPovFast:
if wrestlinglevelhulkharder == False:
    mc "I've stretched you enough Black Hulk. Now I'm going to POUND YOU!"
    $ wrestlinglevelhulkharder = True        
window hide
scene wrestlinglevelhulkhardpovfastvideo with fastdissolve
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide backicon
hide pov
hide sceneicon
with dissolve
window hide
show nexticon:
    xpos 1750 ypos 1020    
show backicon:
    xpos 1700 ypos 300    
show sceneicon:
    xpos 1700 ypos 700    
show slower:
    xpos 1700 ypos 500     
show softer:
    xpos 50 ypos 500     
call screen wrestlinglevelhulkharderpovfast()
screen wrestlinglevelhulkharderpovfast():
    modal True
    button:
        xpos 1700
        ypos 300
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkHarderBackFast")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkHarderPovSlow")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkHarderFast")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkPovFast")
    button:
        xpos 1750
        ypos 1020
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkCum")


label WrestlingLevelHulkHarderBackSlow:
if wrestlinglevelhulkharder == False:
    mc "I've stretched you enough Black Hulk. Now I'm going to POUND YOU!"
    $ wrestlinglevelhulkharder = True        
window hide
scene wrestlinglevelhulkhardbackslowvideo with fastdissolve
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide pov
hide backicon
hide sceneicon
with dissolve
show nexticon:
    xpos 1750 ypos 1020    
show sceneicon:
    xpos 1700 ypos 300    
show pov:
    xpos 1700 ypos 700    
show faster:
    xpos 1700 ypos 500     
show softer:
    xpos 50 ypos 500     

call screen wrestlinglevelhulkharderbackslow()
screen wrestlinglevelhulkharderbackslow():
    modal True
    button:
        xpos 1700
        ypos 300
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkHarderSlow")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkHarderBackFast")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkHarderPovSlow")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkBackSlow")
    button:
        xpos 1750
        ypos 1020
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkCum")

label WrestlingLevelHulkHarderBackFast:
if wrestlinglevelhulkharder == False:
    mc "I've stretched you enough Black Hulk. Now I'm going to POUND YOU!"
    $ wrestlinglevelhulkharder = True        
window hide
scene wrestlinglevelhulkhardbackfastvideo with fastdissolve
hide nexticon
hide faster
hide slower
hide harder
hide softer
hide backicon
hide pov
hide sceneicon
with dissolve
window hide
show nexticon:
    xpos 1750 ypos 1020    
show sceneicon:
    xpos 1700 ypos 300    
show pov:
    xpos 1700 ypos 700    
show slower:
    xpos 1700 ypos 500     
show softer:
    xpos 50 ypos 500     
call screen wrestlinglevelhulkharderbackfast()
screen wrestlinglevelhulkharderbackfast():
    modal True
    button:
        xpos 1700
        ypos 300
        xysize(180, 60)        
        action Jump ("WrestlingLevelHulkHarderFast")
    button:
        xpos 1700
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkHarderBackSlow")
    button:
        xpos 1700
        ypos 700
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkHarderPovFast")
    button:
        xpos 50
        ypos 500
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkBackFast")
    button:
        xpos 1750
        ypos 1020
        xysize(120, 60)        
        action Jump ("WrestlingLevelHulkCum")

label WrestlingLevelHulkCum:
hide faster
hide slower
hide backicon
hide softer
hide harder
hide sceneicon
hide pov
hide nexticon
mc "This fuck session is about to end... With the FLOODING of your tight green monster pussy!"
scene wrestlinglevelhulkfuckcum01 with dissolve
stop channel1
play channel1 "images/sounds/boyorgasm01.mp3" volume 0.8
play sound "images/sounds/moan05.mp3" volume 0.75
hu "AAAH, I can feel his strong spurts!"
window hide
with fastflash
if age >= 20:
    mc "FEEL THE POWER OF MY SUPERCOCK!"
if age >= 18 and age <= 19:
    mc "FEEL THE POWER OF MY TEEN SUPERCOCK!"
scene wrestlinglevelhulkfuckcum02 with dissolve
bw "He's pumping you FULL of his Level Three Super-Cum!!!"
window hide
with hpunch
play sound "images/sounds/moan06.ogg" volume 0.6
hu "It feels so GOOD, OOOH!!!"
scene wrestlinglevelhulkfuckcum03:    
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
mc "RHAAA!!!!"
window hide
with fastflash
play sound "images/sounds/splooge02.mp3"
hu "You're filling me up so much virile seed, Master [name]!"
scene wrestlinglevelhulkfuckcum04:    
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
if impregnatehulk:
    mc "AAAH, gonna give you another load of baby-batter!!!"
if impregnatehulk == False:
    menu:
        "Impregnate She-Hulk (+1 Super-Villain)":
            call Evil
            $ impregnatehulk = True        
            mc "* Gotta keep coming and impregnate her * AAAH!!!"
        "Don't impregnate She-Hulk (+1 Super-Hero)":
            call Good
            mc "AAAH!!!"
window hide
with fastflash
play sound "images/sounds/splooge02.mp3"
bw "Hey, watch out, she might be fertile, The League can't afford to lose her!"
scene wrestlinglevelhulkfuckcum05 with dissolve
stop channel1
play sound "images/sounds/boymoan04.mp3"
mc "Gggg... Too late. May the Super-Gods decide her fate..."
window hide
with vpunch
if impregnatehulk:
    hu "Uuuh, I didn't want that to happen..."
if impregnatehulk == False:
    hu "Uuuh, so much warm splooge inside of me..."
scene wrestlinglevelhulkfuckcum06:    
    subpixel True
    xpos -0.01 ypos -0.01 zoom 1
    linear 6 xpos -0.05 ypos -0.05 zoom 1.05
with dissolve
play sound "images/sounds/panting.mp3"
bw "I think he's done. We served our Harem Master well tonight and he seems to be pleased..."
mc "Yeah... * puff * We all did our Super-Hero duties... Too tired now to fight anything..."
$ renpy.end_replay()
$ wonlevelthreefight = True
jump Main


