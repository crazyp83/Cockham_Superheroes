Cockham Superheroes - Read Me
Game Title: Cockham Superheroes
Developer: EpicLust
Platform: Ren’Py
Version: 0.7 (latest as of November 2024)
Description
Cockham Superheroes is an adult visual novel game developed by EpicLust. In this game, you play as a young, muscle-bound superhero who has recently joined the Cockham League of Justice. Your mission is to fight sex crimes in a pervert-infested city. As you progress, you will face choices that determine whether you use your superpowers to bring notorious super-villains to justice or succumb to the temptation of evil and become a super-villain yourself. The game features explicit adult content, including various sexual themes and scenarios, and is known for its humor and parody elements.
Installation
1.  Download the game package from the official source (e.g., itch.io, Patreon, or other authorized platforms).
2.  Extract the contents of the downloaded file to a folder on your computer.
3.  Run the executable file (e.g., CockhamSuperheroes.exe on Windows) to start the game.
Note: The game is available for Windows, macOS, Linux, and Android. Ensure you download the correct version for your operating system.
System Requirements
•  Operating System: Windows, macOS, Linux, or Android
•  RAM: 2GB minimum (recommended for smooth performance)
•  Graphics: A decent graphics card is recommended for optimal visual quality
•  Storage: Approximately 2.84 GB of free disk space (for version 0.7)
Gameplay
•  The game is a choice-based visual novel where your decisions affect the story’s outcome.
•  You can save your progress at any time and load previous saves to explore different story paths.
•  The game includes missions, quests, and interactions with various characters, often leading to adult content.
•  Some scenes may require specific stats or choices (e.g., superpowers like Super-Senses or Super-Agility). If needed, you can use the in-game console to adjust stats (not available on Android).
Age Restriction
This game contains explicit adult content, including sexual themes, nudity, and mature language. It is intended for players aged 18 and above. Please ensure you are of legal age in your region before playing.
Troubleshooting
•  Game Crashes or Freezes: Try restarting the application. If the issue persists, check for updates or reinstall the game.
•  Save Issues: Avoid saving during certain screens (e.g., galleries or mini-games), as this may cause issues. Saving in your room in the morning is generally reliable.
•  Missing Content or Scenes: Ensure you have the latest version of the game. Some content may require specific choices or stats.
•  Support: Visit the developer’s Patreon page or official itch.io page for additional support and resources.

This “Read Me” provides everything you need to get started with Cockham Superheroes. Enjoy the game responsibly!

iOS with eSign
The iPhone build is an unsigned IPA. eSign downloads it, signs it with your certificate, and installs it. Finished IPAs are attached to GitHub Releases.

The PC build is about 2.8 GB. GitHub Release files have to be under 2 GB, so the iPhone package re-encodes the short video loops that were saved at a very high bitrate. They keep the same pixel size. The pictures stay full size unless that is still not enough. The files in this repository are not changed.

Run a build
A build starts when you push to main, when you push a tag that starts with v, or when you start it yourself. Pushes that only change this readme or the docs folder do not start one.

To start it yourself: on GitHub open Actions, open "Build Ren'Py iOS App", and choose Run workflow.

The job runs on a Mac. When it finishes, open the Releases page. The release name looks like Cockham Superheroes 0.7.12, and the file is Cockham.ipa. The version comes from the game's 0.7 plus the Actions run number.

The workflow signs in with the token GitHub Actions already provides. If creating the release fails with a permissions error, open Settings, then Actions, then General, and set Workflow permissions to "Read and write permissions".

Add the source in eSign
After this file is on main, add this source in eSign once:

https://raw.githubusercontent.com/crazyp83/Cockham_Superheroes/main/docs/esign.json

1. Open eSign and go to the App Store tab.
2. Tap App Source, then the + button.
3. Paste the address above and add it.
4. Download Cockham Superheroes from that source.
5. Open the app under Unsigned.
6. Choose Signature, select your certificate and profile, and install after signing.
7. The build's bundle id is com.crazyp83.cockhamsuperheroes. If your certificate only allows a different id, change the bundle id on the signature screen before you sign.

You can also download Cockham.ipa from the GitHub Release in Safari and share the file into eSign. Use that if the download from the source stops early. GitHub's download link redirects, and some eSign versions handle that redirect better from Safari.

The phone needs a couple of gigabytes free. The app is landscape and needs iOS 13 or later. It will not open until eSign has signed it.

What to check on a phone
Confirm the source loads, the download finishes, and the signed app reaches the main menu with its pictures, movies, and saves. This game was written in Ren'Py 7.2, and the iPhone build uses Ren'Py 8.3.7. If a script from that older version does not run, Ren'Py shows an error screen. A screenshot of that screen shows what to fix.
