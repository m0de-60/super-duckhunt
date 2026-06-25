<img src="https://m0de-60.github.io/web/super-duckhunt-new-logo.png">

<h2>Super DuckHunt Interactive IRC game (zCore Plugin Module)</h2>

<h2><b>BETA TESTING / IN DEVELOPMENT.</b> THIS IS NOT AN OFFICIAL PUBLIC RELEASE!</h2>

<a href="https://m0de-60.github.io/super-duckhunt-web/duckhunt-1-9-9-operators-guide.htm">Click here for OPERATOR'S GUIDE (INSTALLATION & CONFIGURATION)</a>

<a href="https://m0de-60.github.io/super-duckhunt-web/super-duckhunt-help.htm">Click here for HELP PAGE (COMMANDS AND INFO)</a>

<a href="https://m0de-60.github.io/web/index.htm#super-duckhunt">Click here for MORE INFO</a>

Multi-threaded and asyncronous, better and faster, ported from the standalone v1.1.4 with new features and code!

<b>BETA SCRIPT: This is the current beta source code and progress on Super DuckHunt v1.9.9 which is a zCore port of v1.1.4 (v2.0.0 prototype) with some new features and mechanics.</b>

<H2>VERSION & DEVELOPMENT NOTES:</H2>

6-25-2026 Bug fix, player collapsing from fatigue sometimes causes game crash, fixed. User list was still not ammending properly when users were leaving the channel, fixed. (REQUIRES zCore sys_zcore.py UPDATE) Modified !swim to contain *splash* action and also if a player is wearing a rain coat when they use !swim they lose the rain coat. Modified !lastduck to have a more specific message when a duck is in the area, depending on if !bang/!bef is turned on or off.

6-11-2026 Bug fixes and tweaks. When !bang command set is turned off (!bef only) !shop 10 (lucky charm) was not working. Rearranged !duckstats to show only relevent info pertaining to if !bang/!bef are off or on. Reorganized !rules and rearranged to show relevent info pertaining to if !bang/!bef are off or on.

6-7-2026 Bug fix, improperly formatted quotations in a few lines, fixed.

5-25-2026 Bug fix, explosive ammo (and possibly popcorn) were not being deducted properly when the player had 2 ammo/popcorn left. Issue was originally reported with explosive ammo, but when checking through the code I noticed that popcorn may be the same way, and applied similar fix to both. Also noticed a similar crashable issue to the past bug fix for !reload in separate command !reloaf/!bread and fixed that as well.

5-21-2026 Bug fix, game crashing when new users use !reload, order of protocols was not in the proper order. Switched around some processes in !reload and fixed error.

5-20-2026 Another bug fix in !bomb, when bombing a player who has a raincoat, the bomb was not removing the raincoat as it should. Fixed a bug in !shop 17 (gun sabotage) where sabotage was not occuring due to a player having a gun lock when a duck exists.

5-12-2026 Fixed a bug in !bomb that was causing the player to be bombed twice consectutively, second time magically with having a rain coat, even if the player had not purchased one from the shop. Fixed a bug in !duckstats that was causing the game to crash when multiple users would call !duckstats around the same point in time. Fixed a bug in !bef that was causing a crash when trying to amend fatigue incorrectly. Added player stats info to the data map/hash table and changed the behavior of player stats reading/writing to retreive and alter data in the data map/hash table first, before amending to the configuration file. 

5-9-2026 <a href="https://m0de-60.github.io/super-duckhunt-web/duckhunt-1-9-9-operators-guide.htm">Operators guide</a> has been published and uploaded to the website.

5-8-2026 A few text color changes and text tweaks.

5-7-2026 Further and final adjustments made to fatigue. A couple small bug fixes/typo corrections in game text. Also made adjustments to flood control. Added an option to botmaster commands for botmasters to view certain configuration settings live. (Will be detailed in the upcomong operator's guide. Working on it.)

5-3-2026 Further, and should be final, adjustments to illegal camping system. Also changed the befriending/feeding messages when using !bef to show reaction time in the success message as well as tweaked the structure
of the text to look more similar to when shooting a duck.
```dif
BEFORE: [DuckHunt] Neo_Nemesis > FRIEND     The duck ate the piece of popcorn!     \_O< QUAACK!   [BEFRIENDED DUCKS: 2395] [+15 xp]

NEW---: [DuckHunt] Neo_Nemesis > FRIEND     The duck ate the piece of bread in 1.51 seconds!     \_O<   QUAACK!   [+15 xp] [BEFRIENDED DUCKS: 2408]
```

5-2-2026 Added some new information to !duckstats, added 'Camp Count' which will show a user how close they are to an illegal camping penalty, and will indicate if the player has a permit or if free camping is enabled. Also made more adjustments to the camp count in the code, and fixed a bug that was resetting the camp count timer every time a user shot a duck, normally camp count timer starts with first shot, and runs for 2 hours (or specified rule time) then resets. 

5-1-2026 Made some adjustments to fatigue and illegal camping, including time limits. Requires zCore update.

4-30-2026 
```diff 
- Officially upgrading status of this project to BETA TESTING.

- You can try out/test this new version at:
+ irc.sorcery.net #Castle_Anthrax (port 6667, SSL +6697)
+ irc.rizon.net #testduck (port 6667, SSL +6697)
+ irc.freenode.net #DuckHunt (port 6667, SSL +6697)
```


These are the places where I host my bots. Please feel free to come by and try them out. <br>
<b>TO DO LIST: i18n support is coming soon! Along with some more new stuff, and tweaks as beta testing continues. Also working on documentation and some zCore stuff.</b>

4-29-2026 Fixed a bug when player gets a faster reaction time, there was a typo on line 3999 ' reacctime ', corrected to ' reacttime '. Also changed the display text of the !tshot/!totals message.

4-27-2026 Fixed a bug that was causing crashed due to duplicate key entries in duckhunt.cnf. This fix resulted in reworking a lot of the config and splitting the configuration values into multiple files. Every instance running will have duckhunt_servername_channel_name.cnf where config sections [servername_channelname] and [servername_channelname_ducks] will now be located. Each server and channel now has its own config file that is self generated by the script, and requires no additional new files to be installed. duckhunt.cnf will only be used for thread identification for the channels and servers where duckhunt will run on the bot. Configuration will be done through the bot, similar to how it is done in version 1.1.4. Also made some more changes to sys_zcore, so zCore update will be required as well.

4-26-2026 Finished on-the-fly configuration, allowing botmasters to change core configuration through bot ' /msg duckhunt ' commands while the bot is running, similar to what is found in 1.1.4. Added !help and !about as well. Fixed bug in rules configuration that wasn't allowing camping permits to be changed. 

4-25-2026 Finished !tshot stuff, "total stats" is now the new name. Includes totals, daily, weekly and monthly statistics for shot ducks and fed (befriended) ducks. Added command ' /msg duckhunt boost #channel player ' from 1.1.4, for bot masters/admins to use to boost a player who is stuck with no ammo/bread and not enough xp to buy more ammo/bread.

4-23-2026 More bug fixes, also added new command ' !release ' for bot masters/admins to use to release their own or a player's illegal camping penalty free of charge. Also fixed bugs in sys_zcore relative to duckhunt problems, this also requires another zCore update.

4-17-2026 Added stats reset function and command, fixed some bugs in !topduck, also made changes in sys_zcore.py for user list storage fix for a bug where DuckHunt is not recognizing users in the channel properly. (zCore update required!)

12-26-2025 Added flood control

10-30-2025 Added functions for top shot, but still need to add the functions in game for the total shot. Updated golden duck structures to have variable xp based on duck HP and misses. Tweaked fatigue values. Next will be to finish total shot and add flood protection and also, fell into the cracks, reset functions. Then i18n.

09-26-2025 Changed duckstats to include fatigue and easier reading. More changes to duckstats coming. Fatigue and illegal camping processes 90% completed and working smoothly, needs tweaking and to add some stuff to allow fatigue and camping penalties to be toggled and adjusted. Camping Permits and Coffee now available in shop; items 25 and 26. <b>NEXT THING TO BE DONE:</b> add the top shot counter and reset functions. <b>ON THE IMMEDIATE TO DO LIST:</b> 1) Flood protection and controls. 2) Improving Golden Duck structure to allow for a variable XP to be earned, the more HP the golden duck has + amount of misses will determine golden duck XP, and eliminated the fixed XP for golden ducks. 3) full i18n support (eventually).

06-18-2025 Working on adding some new features to v1.9.9 for testing before moving to v2.0.0 adding some things to increase difficulty and even playing field. This includes camping permits/illegal camping penalties and fatigue, still incomplete but operational.

02-06-2025 Port is 90% finished, progress posted in duckhunt.py, still needs bug testing and tweaking. v1.9.9. RELEASE WILL INCLUDE i18n, <b>also requires updating your zCore.</b> (New stuff, improvements and more progress)

11-27-2024 Initial posting of incomplete progress. v1.9.9 is the base code for v2.0.0
