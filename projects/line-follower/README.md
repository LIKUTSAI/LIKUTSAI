# Arduino line follower


The Arduino Uno reads infrared sensors and drives two DC motors through a motor driver. A change in the detected track position calls for a change in relative motor drive, bringing the robot back toward the line. The distinguishing measurement for a future trial is recovery after a turn, with track geometry and speed held constant.




## Control diagram

![Line follower control loop](diagram.svg)
