# Mudskipper robot prototype

This is an earlier servo-driven build from the TerraSkipper project. I wanted to see how a robot could use fins and a tail to move, taking inspiration from the way a mudskipper moves between land and water.

I spent around 33 hours on the initial design and planning in September 2025. The design used a Raspberry Pi Pico W, five servos for movement and sensor positioning, and a plan for pH and TDS measurements.

![Robot design](Images/2.png)
![PCB design](Images/pp1.png)
![Circuit schematic](Images/s1.png)

## What's in this version

The uploaded MicroPython code drives the servos and uses an ultrasonic sensor to pause movement when an obstacle is closer than 40 cm. It also cycles the sensor placement servos. Soil pH and TDS collection are part of the project idea, but aren't implemented in this script.

## Files

- [CAD](CAD/) — SolidWorks assembly and STEP model
- [Schematic](Mudskipper%20Circuit%20Diagram%20SCHEMATICC.kicad_sch) and [PCB](Mudskipper%20Circuit%20Diagram%20SCHEMATICC.kicad_pcb) — KiCad files
- [code logic.py](code%20logic.py) — MicroPython movement and obstacle-stop code
- [Build journal](Journal%20m.md) — notes from the build
- [Test video](Test%20video.mp4) and [simulation](Simulation%20video%20.mp4)
- [Images](Images/) — design screenshots and build photos

For the later DC-motor version, go to [TerraSkipper V2](https://github.com/ZIZO932/Terraskipper-V2).
