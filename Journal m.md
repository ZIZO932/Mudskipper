# Build Journal: The Mudskipper soft robot
**Total Time:** 33 Hours  
**Timeline:** 7 Days (Feb 9 – Feb 15)  

---

## The past work (Septemper 2025)
In September 2025, I worked on building a mudskipper-inspired soft robot for agriculture and spent around 32 hours designing and planning everything. I researched how mudskippers move and tried to copy their fin and tail motion into a robot that could move through muddy or salty soil. I chose a Raspberry Pi Pico W with five servos for movement and sensor positioning, and I integrated pH and TDS sensors to analyze soil.
![Alt text](/Images/2.png) ![Alt text](/Images/pp1.png) ![Alt text](/Images/s1.png)

---
## Day 1 – Feb 9: Simulation and tweaking
**Time spent:** 4 hours  

I started the robot actual journy with a simulation. I spent the afternoon running a Motion Analysis in SolidWorks to simulate the mudskipper. It turns out that what looks cool in my head doesn't always play nice with physics. The initial simulation showed that the pectoral fin joints were under way more stress.
I spent the rest of the session tweaking the CAD to add some fillets for strength and simulating the torque requirements for the servos. I’m glad I did; I realized the tail servo needed a more aggressive swing to actually displace enough weight to move forward. It’s a lot cheaper to have SolidWorks crash than it is to watch a servo melt or a 3D printed limb snap in the field.
![Alt text](/Images/s3.png)

## Day 2 – Feb 10: The initial prototype
**Time spent:** 4.5 hours  

i started the first print where i printed it in schools 3d printer where when i came back I had a perfectly printed mudskipper body... for an ant. I realized i didnt scale the design correctly during the export from solidworks. Everything was about 25% too small. No way the Pico W or the battery pack was fitting in there. I spent the rest of the night re-scaling the STL files and tweaking the wall thickness.


## Day 3 – Feb 11: Body printing and servos mounting
**Time spent:** 5 hours  

Round two of printing went way better. The scale is spot on now. I spent most of the day "cleaning up" the print sanding down the rough edges (PLA dust everywhere) and drilling out the pivot holes for the pectoral fins so they’d move smoothly. I started mounting the five servos into their slots. Seeing the "skeleton" finally take shape was such a win. The tail servo was a tight fit, but some strategic filing got it seated.
![Alt text](/Images/b.jpeg) ![Alt text](/Images/1.jpeg)

## Day 4 – Feb 12: Power & Wiring
**Time spent:** 5.5 hours  

Wiring day.. I’m running a 3S2P battery pack, which is plenty of power, but I had to carefully wire in a buck converter to drop that voltage down so I didn't fry the Pico. I spent hours soldering the power rail for the servos and getting the TDS (Total Dissolved Solids) sensor integrated. Cable management is a nightmare in such a small hull, but I managed to tuck most of it away.
![Alt text](/Images/6.jpeg) ![Alt text](/Images/4.jpeg)

## Day 5 – Feb 13: Screen and GPS
**Time spent:** 5 hours  

Shifted focus to the "operator console" (the Arduino Uno). I mounted the TFT shield, which is great, but it hogs almost all the pins. I had to literally snip the SD card pins off the shield just to free up some GPIOs for the GPS module. It felt wrong to break the hardware, but it worked! By the end of the night, I was getting a flickering GPS lock through my window.
![Alt text](/Images/8.jpeg)

## Day 6 – Feb 14: Movment code
**Time spent:** 5 hours  

Valentine’s Day? Nope, just me and my robot. I spent today in VS Code writing the movement logic for the Pico W. I had to coordinate the two pectoral fins and the tail to create a "scooting" motion. It’s harder than it looks—if the timing is off, it just wiggles in place. After a lot of trial and error, I got the servos moving. I also got the TDS sensor data streaming to the console.
![Alt text](/Images/c1.png)

## Day 7 – Feb 15: Troubleshooting and test video
**Time spent:** 4 hours  

The "Big Merge." I hooked everything up—Pico, Arduino, GPS, Sensors, and the Seed Hopper. I had a massive jittering issue at first where the servos were jumping all over the place. I realized it was a common ground issue between the two microcontrollers. One extra jumper wire later, and it was rock solid. 
![Alt text](/Images/c2.png)
---
