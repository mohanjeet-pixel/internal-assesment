"""Question bank for the staged assessment, transcribed from the HR PDFs.

Sources: Mechanical_Assessment_QA_Master, Electrical_Assessment_QA_Master,
Electronics_Assessment_Bull_Machines, Bull_Mindset_Quiz_Answer_Key, GK_Quiz_Answer_Key.

Aptitude: "Apti Answer.docx" (26 questions, APT001-APT026). Figures extracted from the
document are in app/question_images/aptitude/ and embedded as data URIs.
  Key corrected: Q17 GATE -> 5247 is option C (source key B). HR to confirm.
  Kept as in the source: Q18 options A and D are both "5 km". HR to confirm.
  Edits: superscript degrees restored (600 -> 60°, 300 -> 30°); the √3 in Q12, an image in the
  source, written as text; "How for" -> "How far"; "head at" -> "held at"; stray "2)" in Q26
  removed; Q8 reworded for clarity (same meaning and key); "degree Celsius" -> "°C".

Text corrections made while transcribing (spelling only, no change of meaning or key):
  GK: "Charles Babage" -> "Charles Babbage"; "Rudolf Diese" -> "Rudolf Diesel";
      "420 km/h 2" -> "420 km/h" (stray footnote mark); "Aluminum" -> "Aluminium";
      Q10 option grammar ("Forces converge ...").
  Mindset 14: "feed back" -> "feedback".
"""
import base64
import re
from datetime import datetime, timezone
from pathlib import Path

SEC_APT = "Aptitude"
SEC_MIND = "Mindset"
SEC_GK = "General Knowledge"
SEC_MECH = "Technical - Mechanical"
SEC_ELEC = "Technical - Electrical"
SEC_ELN = "Technical - Electronics"

# (topic, question, [options A-D], key letter)
MECHANICAL = [
    ("Engineering Mechanics", "Which of the following quantities is a vector quantity?",
     ["Mass", "Volume", "Force", "Temperature"], "C"),
    ("Engineering Mechanics", "What is the SI unit of force?",
     ["Newton (N)", "Joule (J)", "Pascal (Pa)", "Kilogram (kg)"], "A"),
    ("Engineering Mechanics", "What is the relationship between mass and weight?",
     ["They are the same", "Mass is the amount of matter; weight is the force due to gravity",
      "Weight is the amount of matter; mass is the force due to gravity", "They are unrelated"], "B"),
    ("Engineering Mechanics",
     "By Newton's first law, an object stays at rest or in uniform motion unless acted upon by ____.",
     ["An unbalanced force", "A balanced force", "Friction", "Gravity"], "A"),
    ("Thermodynamics", "What is the primary focus of thermodynamics?",
     ["Study of heat and temperature only", "Study of energy and its transformations",
      "Study of thermal conductivity", "Study of mechanical properties of materials"], "B"),
    ("Thermodynamics", "Which law states that energy cannot be created or destroyed, only transformed?",
     ["Zeroth Law", "Second Law", "First Law", "Third Law"], "C"),
    ("Thermodynamics", "Which process involves no heat transfer into or out of the system?",
     ["Isothermal", "Adiabatic", "Isobaric", "Isochoric"], "B"),
    ("Fluid Mechanics", "Which fluid property describes resistance to flow?",
     ["Density", "Viscosity", "Surface tension", "Buoyancy"], "B"),
    ("Fluid Mechanics", "Which flow has smooth, orderly movement of particles in parallel layers?",
     ["Laminar", "Turbulent", "Transitional", "Steady"], "A"),
    ("Fluid Mechanics", "Which equation relates pressure, velocity and elevation in a fluid flow?",
     ["Newton's Second Law", "Pascal's Law", "Bernoulli's Equation", "Archimedes' Principle"], "C"),
    ("Materials Science", "What is the primary focus of materials science?",
     ["Studying the properties of materials", "Designing new materials",
      "Understanding material behavior", "All of the above"], "D"),
    ("Materials Science", "Which of the following is not a primary classification of materials?",
     ["Metals", "Polymers", "Ceramics", "Solids"], "D"),
    ("Materials Science", "What is the primary bonding mechanism in metals?",
     ["Ionic", "Covalent", "Metallic", "Van der Waals"], "C"),
    ("Machine Design", "What is the primary goal of machine design?",
     ["To minimize cost", "To maximize efficiency", "To ensure safety", "To meet functional requirements"], "D"),
    ("Machine Design", "Which of the following is NOT considered a type of machine element?",
     ["Gear", "Shaft", "Bracket", "Bearing"], "C"),
    ("Machine Design", "Which gear is used to change the direction of rotation?",
     ["Spur gear", "Helical gear", "Bevel gear", "Rack and pinion"], "C"),
    ("Heat Transfer", "Which mode of heat transfer does not require a medium?",
     ["Conduction", "Radiation", "Convection", "None of the above"], "B"),
    ("Heat Transfer", "Which of the following is an example of conduction?",
     ["Heating a room using a heater", "Cooling of hot coffee through contact with a cooler surface",
      "Heat transfer in a fluid due to density differences", "Heat transfer through electromagnetic waves"], "B"),
    ("Heat Transfer", "Which property measures a material's ability to conduct heat?",
     ["Density", "Specific heat", "Temperature", "Thermal conductivity"], "D"),
    ("Manufacturing Processes", "Which process involves removing material from a workpiece?",
     ["Casting", "Forging", "Machining", "Welding"], "C"),
    ("Manufacturing Processes", "What is the primary purpose of a lathe?",
     ["Forming metal parts", "Joining metal parts", "Shaping metal parts", "Removing material from metal parts"], "D"),
    ("Manufacturing Processes",
     "Which process shapes materials by compressive forces applied through dies or hammers?",
     ["Milling", "Turning", "Forging", "Drilling"], "C"),
    ("Quality", "What is the primary goal of quality control in manufacturing?",
     ["Maximizing production speed", "Minimizing material cost",
      "Ensuring products meet specified standards", "Increasing equipment efficiency"], "C"),
    ("Quality", "Which of the following is NOT a phase of Six Sigma (DMAIC)?",
     ["Define", "Measure", "Analyze", "Standardize"], "D"),
    ("Quality", "Which statistical tool is commonly used to analyze variation in a process?",
     ["Histogram", "Scatter plot", "Box plot", "Control chart"], "D"),
]

ELECTRICAL = [
    ("Circuit Theory", "Which element cannot be analyzed using Ohm's law?",
     ["Capacitors", "Inductors", "Transistors", "Resistance"], "C"),
    ("AC Fundamentals", "Which statement about alternating current is incorrect?",
     ["Frequency is zero", "Magnitude changes with time",
      "Can be transmitted long distances with less power loss", "Flows in both directions"], "A"),
    ("Electrostatics", "What is the direction of electron drift velocity with respect to the electric field?",
     ["Same as the field", "Opposite to the field", "Perpendicular, positive direction",
      "Perpendicular, negative direction"], "B"),
    ("Circuit Theory", "Current density when 30 A passes through a 0.5 m² cross-section?",
     ["7.5 A/m²", "15 A/m²", "60 A/m²", "120 A/m²"], "C"),
    ("Circuit Theory", "R1 and R2 are in series and R1 > R2. Which is correct about power consumed?",
     ["R1 consumes more", "R2 consumes more", "Both consume the same", "Cannot be established"], "A"),
    ("Electrostatics", "What kind of quantity is electric potential?",
     ["Vector", "Tensor", "Scalar", "Dimensionless"], "C"),
    ("Transformers", "Primary turns in a 200/1000 V transformer if emf per turn is 10 V?",
     ["5", "10", "20", "40"], "C"),
    ("AC Fundamentals", "Correct representation of average value in an AC circuit?",
     ["RMS / Form factor", "RMS × Form factor", "RMS / Peak factor", "RMS × Peak factor"], "A"),
    ("Electrostatics", "How many electrons make up 2 coulombs?",
     ["6.24 × 10¹⁸", "12.48 × 10¹⁸", "1.602 × 10¹⁹", "3.204 × 10¹⁹"], "B"),
    ("Basics", "What is responsible for current flow?",
     ["Protons", "Electrons", "Nucleus", "Protons and electrons"], "B"),
    ("Basics", "On which factor does the resistivity of a material depend?",
     ["Temperature", "Area of cross-section", "Length", "All of the above"], "A"),
    ("Basics", "What is an electrical circuit?",
     ["Device that generates electricity", "Device that stores electricity",
      "Path along which current can flow", "Device that measures electricity"], "C"),
    ("Protection", "What is a circuit breaker?",
     ["Converts electrical to mechanical energy", "Stores electrical energy", "Measures electrical energy",
      "Interrupts current when it exceeds a safe level"], "D"),
    ("Transformers", "What is a transformer?",
     ["Converts AC to DC", "Stores electrical energy", "Regulates electrical energy",
      "Changes the voltage level of AC"], "D"),
    ("Machines", "Which motor is most common in industry?",
     ["DC motor", "AC induction motor", "Stepper motor", "Brushless DC motor"], "B"),
    ("Components", "Function of a capacitor in a circuit?",
     ["Store electrical energy", "Convert AC to DC", "Regulate voltage", "Control current flow"], "A"),
    ("Power Electronics", "Which circuit converts AC to DC?",
     ["Rectifier", "Amplifier", "Filter", "Oscillator"], "A"),
    ("Machines", "Which motor is commonly used in elevators and cranes?",
     ["DC motor", "AC induction motor", "Stepper motor", "Synchronous motor"], "A"),
    ("Basics", "Magnesium vapour in a lamp gives",
     ["Green light", "Yellow light", "Blue light", "Red light"], "A"),
    ("Basics", "Conductors A and B, same material, lengths l and 2l, radii r and 2r. Ratio of specific resistance?",
     ["1:3", "1:1", "1:4", "1:5"], "B"),
    ("Circuit Theory", "Which theorem applies to both linear and non-linear circuits?",
     ["Superposition", "Thevenin's", "None of the above", "Norton's"], "C"),
    ("Machines", "Which motor has insufficient starting torque, for the same HP rating and full-load speed?",
     ["Three-phase induction", "Shunt", "Synchronous", "Differential compound"], "C"),
    ("Power Electronics", "Primary function of a rectifier in power electronics?",
     ["Convert AC to DC", "Convert DC to AC", "Step up voltage", "Step down voltage"], "A"),
    ("Electrostatics", "What is constant for a charged spherical shell?",
     ["Potential outside", "Potential inside", "Field outside", "Field inside"], "B"),
    ("Electrostatics", "Where does electrostatic shielding occur in a charged spherical shell?",
     ["Where potential outside is zero", "Where potential inside is zero",
      "Field outside the shell is zero", "Field inside the shell is zero"], "D"),
    ("AC Fundamentals", "Correct representation of peak value in an AC circuit?",
     ["RMS / Peak factor", "RMS × Form factor", "RMS / Form factor", "RMS × Peak factor"], "D"),
    ("Machines", "Motor used in heavy construction equipment for high torque?",
     ["Synchronous", "Induction", "DC series", "Stepper"], "C"),
    ("Basics", "Relationship between V, I and R?",
     ["V = I/R", "V = I²R", "V = IR", "V = R/I"], "C"),
    ("Machines", "Which is a method of DC motor speed control?",
     ["Varying armature voltage", "Changing frequency", "Altering magnetic flux", "Both A and C"], "D"),
    ("Machines", "A 3-phase induction motor is mainly used for which load?",
     ["Variable speed, low torque", "Constant speed, high torque", "Variable speed, high torque",
      "High speed, low torque"], "B"),
    ("Machines", "Which braking recovers energy?",
     ["Plugging", "Regenerative", "Dynamic", "Eddy current"], "B"),
    ("Control Systems", "In a control system, feedback is used to",
     ["Increase input signal", "Reduce steady-state error", "Amplify noise", "None of the above"], "B"),
    ("Components", "Which component stores energy in an electric field?",
     ["Resistor", "Inductor", "Capacitor", "Diode"], "C"),
    ("Transformers", "Usual efficiency range of a transformer?",
     ["60-70%", "70-80%", "90-99%", "100%"], "C"),
    ("Machines", "Used for high-precision position control in robotics?",
     ["Stepper motor", "Induction motor", "DC shunt motor", "Synchronous motor"], "A"),
    ("Power Electronics", "Advantage of IGBT over MOSFET?",
     ["Lower switching speed", "Higher switching losses", "Higher power handling capacity", "Less efficient"], "C"),
    ("Construction Equipment", "Which component controls hydraulic pump speed in a construction vehicle?",
     ["Microcontroller", "Variable Frequency Drive", "PLC", "Servo motor"], "B"),
    ("Machines", "What happens when an induction motor rotor runs at synchronous speed?",
     ["Maximum torque is developed", "No torque is produced", "Maximum current is drawn", "The motor stalls"], "B"),
    ("AC Fundamentals", "Power factor of an AC system is a measure of",
     ["System efficiency", "Reactive power", "Ratio of real to apparent power", "Voltage regulation"], "C"),
    ("Construction Equipment", "Sensor commonly used to measure position in construction equipment?",
     ["LVDT", "Thermocouple", "Strain gauge", "Tachometer"], "A"),
    ("Power Electronics", "In which converter is output always greater than input?",
     ["Buck", "Boost", "Buck-boost", "Flyback"], "B"),
    ("AC Fundamentals", "True for a series RLC circuit at resonance?",
     ["Impedance is maximum", "Current is minimum", "Power factor is zero",
      "Voltage and current are in phase"], "D"),
    ("Control Systems", "Diagram most commonly used in control systems?",
     ["Block diagram", "Wiring diagram", "Flowchart", "P&ID"], "A"),
    ("Construction Equipment", "Main purpose of a flywheel in construction equipment?",
     ["Store energy", "Reduce vibration", "Maintain constant speed", "All of the above"], "D"),
    ("Control Systems", "Control strategy widely used for precise equipment movement?",
     ["Proportional", "PID", "ON-OFF", "Derivative"], "B"),
    ("Construction Equipment", "Most common battery for electric construction equipment?",
     ["Lead-acid", "Nickel-cadmium", "Lithium-ion", "Zinc-carbon"], "C"),
    ("Instrumentation", "Role of a transducer?",
     ["Store electrical energy", "Convert one form of energy into another", "Amplify signals",
      "Filter signals"], "B"),
    ("Automation", "Primary function of a PLC in industrial automation?",
     ["Control electric motors", "Monitor temperature", "Execute programmed logic",
      "Provide sensor feedback"], "C"),
    ("Machines", "Why is a motor first connected in star in a star-delta starter?",
     ["To reduce voltage", "To increase current", "To limit starting current", "To increase speed"], "C"),
    ("Protection", "Which device protects heavy equipment from short circuits?",
     ["Circuit breaker", "Contactor", "Transistor", "Transformer"], "A"),
]

ELECTRONICS = [
    ("Basic Electronics", "Which of the following is a passive component?",
     ["Transistor", "Resistor", "Op-amp", "SCR"], "B"),
    ("Basic Electronics", "What is the unit of capacitance?", ["Henry", "Ohm", "Farad", "Siemens"], "C"),
    ("Basic Electronics", "What is the typical forward voltage drop of a silicon diode?",
     ["0.7 V", "0.2 V", "1.5 V", "5 V"], "A"),
    ("Basic Electronics", "Which diode is commonly used for voltage regulation?",
     ["LED", "Photodiode", "Varactor diode", "Zener diode"], "D"),
    ("Analog Electronics", "What are the three terminals of a BJT?",
     ["Gate, Drain, Source", "Base, Collector, Emitter", "Anode, Cathode, Gate", "Input, Output, Ground"], "B"),
    ("Analog Electronics", "The input impedance of an ideal op-amp is",
     ["Zero", "100 ohms", "Infinite", "1 kilo-ohm"], "C"),
    ("Analog Electronics", "Which circuit removes ripple after rectification?",
     ["Filter", "Oscillator", "Clipper", "Multivibrator"], "A"),
    ("Digital Electronics", "Which of the following is a universal gate?", ["AND", "OR", "XOR", "NAND"], "D"),
    ("Digital Electronics", "What is the binary equivalent of decimal 10?",
     ["1001", "1010", "1100", "0110"], "B"),
    ("Digital Electronics", "Which device stores one bit of data?",
     ["Multiplexer", "Decoder", "Flip-flop", "Adder"], "C"),
    ("Microcontrollers and Embedded Systems", "What mainly distinguishes a microcontroller from a microprocessor?",
     ["Memory and I/O are built into the chip", "It has no CPU", "It cannot be programmed",
      "It works only on AC"], "A"),
    ("Microcontrollers and Embedded Systems", "What does an ADC do?",
     ["Converts digital to analog", "Amplifies current", "Stores programs", "Converts analog to digital"], "D"),
    ("Microcontrollers and Embedded Systems",
     "Which technique is commonly used to control a proportional solenoid valve from a controller?",
     ["Amplitude modulation", "Pulse Width Modulation (PWM)", "Frequency multiplexing", "Rectification"], "B"),
    ("Microcontrollers and Embedded Systems", "Which memory retains data when power is off?",
     ["RAM", "Cache", "Flash", "CPU register"], "C"),
    ("Sensors and Instrumentation", "Which sensor is commonly used to measure engine coolant temperature?",
     ["NTC thermistor", "LVDT", "Strain gauge", "Proximity sensor"], "A"),
    ("Sensors and Instrumentation", "Which sensor is commonly used to measure engine speed?",
     ["Thermocouple", "Load cell", "Float sensor", "Hall effect sensor"], "D"),
    ("Sensors and Instrumentation", "Which signal range is a common industrial standard for sensor transmission?",
     ["0-1 A", "4-20 mA", "230 V AC", "1-2 µA"], "B"),
    ("Vehicle Communication and Telematics",
     "Which protocol is most widely used for communication between ECUs in construction equipment?",
     ["HDMI", "VGA", "CAN bus", "SATA"], "C"),
    ("Vehicle Communication and Telematics", "What is the purpose of the 120 ohm resistors at the ends of a CAN bus?",
     ["Prevent signal reflections", "Increase supply voltage", "Store data", "Charge the battery"], "A"),
    ("Vehicle Communication and Telematics", "Geo-fencing in a machine telematics system is used to",
     ["Cool the engine", "Increase hydraulic pressure", "Charge the battery",
      "Alert when a machine crosses a set boundary"], "D"),
    ("Vehicle Communication and Telematics", "Which technology gives the location of a machine?",
     ["RFID only", "GPS", "Infrared", "HDMI"], "B"),
    ("Power Electronics and Vehicle Electronics", "Which device protects a circuit from reverse battery polarity?",
     ["Capacitor", "Inductor", "Series diode", "Potentiometer"], "C"),
    ("Power Electronics and Vehicle Electronics", "Why is a flyback diode connected across a relay coil?",
     ["To suppress the voltage spike at switch-off", "To increase coil current",
      "To rectify the mains supply", "To reduce coil resistance"], "A"),
    ("Power Electronics and Vehicle Electronics", "What is the function of an ECU in an engine?",
     ["Store fuel", "Lubricate parts", "Generate hydraulic power",
      "Control engine functions using sensor inputs"], "D"),
    ("Power Electronics and Vehicle Electronics", "Which instrument is used to view a signal waveform?",
     ["Multimeter", "Oscilloscope", "Megger", "Tachometer"], "B"),
]

GK = [
    ("Who developed the first programmable computer?",
     ["Charles Babbage", "Tommy Flowers", "Steve Jobs", "Bill Gates"], "B"),
    ("What type of steel has carbon as its principal hardening agent?",
     ["Stainless Steel", "High Speed Steel", "Carbon steel", "Mild Steel"], "C"),
    ("A capacitor stores energy. Is the energy stored as?",
     ["Magnetic field", "Static Field", "Electric field", "All of the above"], "C"),
    ("Which Auto brands also produce construction equipment vehicles?",
     ["VW", "Hyundai", "Toyota", "BMW"], "B"),
    ("What is the smallest car model ever made?",
     ["Peel P50", "VW Beetle", "Tata Nano", "Daewoo Matiz"], "A"),
    ("Who is known for inventing the gas-powered internal combustion engine?",
     ["Rudolf Diesel", "Giovanni Agnelli", "Karl Benz", "Nicolaus Otto"], "D"),
    ("What is a large molecule with two alternating mers known as?",
     ["Cross-linked Polymer", "Natural Polymer", "Copolymer", "Linear Polymer"], "C"),
    ("Which device measures the velocity of a bullet?",
     ["Chronograph", "Radar Gun", "Laser Speed Gun", "Anemometer"], "A"),
    ("What is the mixing of gases due to molecular motion called?",
     ["Emulsion", "Diffusion", "Dilation", "Osmosis"], "B"),
    ("What is a concurrent force system?",
     ["Forces converge opposite to each other", "Forces converge perpendicular to each other",
      "Forces converge at a single point", "Forces converge at equal distance"], "C"),
    ("What is the force of attraction on a body called?",
     ["Electrostatic", "Gravity", "Magnetic", "Van der Waals force"], "B"),
    ("What do we call fluids at rest?",
     ["Static Fluids", "Still fluids", "Stable Fluids", "Stable fluids"], "A"),
    ("What is the most abundant metal in nature?",
     ["Iron", "Copper", "Mercury", "Aluminium"], "D"),
    ("What does ABS stand for in automotive technology?",
     ["Accelerator Brake Clutch", "Advanced Brake System", "Anti-lock Braking System",
      "Advanced BUS System"], "C"),
    ("Which company produces the Mustang sports car?",
     ["Mercedes Benz", "Chrysler", "VW", "Ford"], "D"),
    ("Who invented the first automobile?",
     ["Karl Benz", "Enzo Ferrari", "Ferruccio Lamborghini", "Ettore Bugatti"], "A"),
    ("What is the top speed of the Bugatti Chiron?",
     ["318 km/h", "320 km/h", "420 km/h", "518 km/h"], "C"),
    ("Which Japanese automaker produces the Prius hybrid vehicle?",
     ["Toyota", "Honda", "Nissan", "Mazda"], "A"),
    ("What does an SUV stand for?",
     ["Support Utility Vehicle", "Spare Utility Vehicle", "Standard Utility Vehicle", "Sport Utility Vehicle"], "D"),
    ("What is the purpose of a spoiler on a car?",
     ["Improve Style", "Improve aerodynamics", "Improve mileage", "All these"], "B"),
    ("What is the purpose of an alternator in a vehicle's electrical system?",
     ["To generate electrical power", "To generate compressed air", "To circulate Coolant",
      "To treat the exhaust gas"], "A"),
    ("What does CVT stand for in automotive terminology?",
     ["Common Valve Train", "Continuously Variable Turbo", "Continuously Variable Transmission",
      "Common Valve Turbo"], "C"),
    ("Which automotive technology assists drivers in maintaining a safe distance from the vehicle ahead "
     "by automatically adjusting speed?", ["ACC", "ABS", "FCW", "RWD"], "A"),
    ("Which German automaker produces the 911 sports car?",
     ["VW", "BMW", "Mercedes-Benz", "Porsche"], "D"),
    ("What is the purpose of a turbocharger in an engine?",
     ["Increase engine power", "Compressing air", "Booster", "Fuel injection"], "A"),
]

# Mindset quiz: statement, direction. fixed = points 0,1,2,3 ; growth = 3,2,1,0
# (columns: Strongly Agree, Agree, Disagree, Strongly Disagree). Maximum 20 x 3 = 60.
MINDSET_OPTIONS = ["Strongly Agree", "Agree", "Disagree", "Strongly Disagree"]
MINDSET = [
    ("Your intelligence is something very basic about you that you can't change very much.", "fixed", "ability"),
    ("No matter how much intelligence you have, you can always change it quite a bit.", "growth", "ability"),
    ("You can always substantially change how intelligent you are.", "growth", "ability"),
    ("You are a certain kind of person, and there is not much that can be done to really change that.",
     "fixed", "personality"),
    ("You can always change basic things about the kind of person you are.", "growth", "personality"),
    ("Music talent can be learned by anyone", "growth", "ability"),
    ("Only a few people will be truly good at sports – you have to be “born with it.”", "fixed", "ability"),
    ("Math is much easier to learn if you are male or maybe come from a culture who values math.",
     "fixed", "ability"),
    ("The harder you work at something, the better you will be at it.", "growth", "ability"),
    ("No matter what kind of person you are, you can always change substantially.", "growth", "personality"),
    ("Trying new things is stressful for me and I avoid it.", "fixed", "ability"),
    ("Some people are good and kind, and some are not – it's not often that people change.",
     "fixed", "personality"),
    ("I appreciate when people, parents, coaches, teachers give me feedback about my performance.",
     "growth", "ability"),
    ("I often get angry when I get feedback about my performance.", "fixed", "ability"),
    ("All human beings without a brain injury or birth defect are capable of the same amount of learning.",
     "growth", "ability"),
    ("You can learn new things, but you can't really change how intelligent you are.", "fixed", "ability"),
    ("You can do things differently, but the important parts of who you are can't really be changed.",
     "fixed", "personality"),
    ("Human beings are basically good, but sometimes make terrible decisions.", "growth", "personality"),
    ("An important reason why I do my school work is that I like to learn new things.", "growth", "ability"),
    ("Truly smart people do not need to try hard.", "fixed", "ability"),
]
# (minimum points, label), highest first. Source: Bull_Mindset_Quiz_Answer_Key.
MINDSET_BANDS = [(45, "Strong Growth Mindset"), (34, "Growth Mindset with some Fixed ideas"),
                 (21, "Fixed Mindset with some Growth ideas"), (0, "Strong Fixed Mindset")]

# Aptitude paper. Source: "Apti Answer.docx" (HR). Figures are in app/question_images/aptitude/.
# (topic, question, options A-.., key, question image file or None, shuffle options)
# An option written as "img:<file>" is a picture option.
APTITUDE = [
    ("Averages", "The average temperature for Monday, Tuesday and Wednesday was 40 °C. The average for Tuesday, "
     "Wednesday and Thursday was 41 °C, and that for Thursday being 45 °C. What was the temperature on Monday?",
     ["42 °C", "50 °C", "45 °C", "40 °C"], "A", None, True),
    ("Averages", "A batsman has a certain average of runs for 16 innings. In the 17th innings, he makes a score of "
     "85 runs, thereby increasing the average by 3. What is the average before the 17th innings?",
     ["30", "32", "34", "35"], "C", None, True),
    ("Calendar", "If 3rd December 2000 was Sunday, what day was 3rd January 2001?",
     ["Friday", "Thursday", "Wednesday", "Sunday"], "C", None, True),
    ("Coding-decoding", "In a code, CORNER is written as GSVRIV. How can CENTRAL be written in that code?",
     ["DFOUSBM", "GIRXVEP", "GNFJKER", "None of these"], "B", None, False),
    ("Counting figures", "Find the number of triangles in the given figure.",
     ["36", "40", "28", "32"], "A", "apt05_q.png", True),
    ("Figure series", "Select the figure that will come next in the following series.",
     ["img:apt06_a.png", "img:apt06_b.png", "img:apt06_c.png", "img:apt06_d.png"], "D", "apt06_q.png", True),
    # Options are the letters printed under the figure, so their order is fixed.
    ("Odd one out", "Find the odd one out.", ["A", "B", "C", "D"], "D", "apt07_q.png", False),
    ("Cubes", "A big cube is made of small cubes. After its surface is coloured, 24 small cubes have exactly two "
     "coloured faces. How many small cubes are there in the big cube?",
     ["64", "24", "125", "343"], "A", None, True),
    ("Pattern completion", "Select the option figure which, when placed in the blank space of the problem figure, "
     "would complete the pattern.",
     ["img:apt09_a.png", "img:apt09_b.png", "img:apt09_c.png", "img:apt09_d.png"], "D", "apt09_q.png", True),
    ("Fractions", "Which of the following fractions is the smallest?  7/6, 7/9, 4/5, 5/7",
     ["7/6", "7/9", "4/5", "5/7"], "D", None, True),
    ("Heights and distances", "The top of a 15-metre-high tower makes an angle of elevation of 60° with the bottom "
     "of an electric pole and an angle of elevation of 30° with the top of the pole. What is the height of the "
     "electric pole?", ["5 metres", "8 metres", "10 metres", "12 metres", "None of these"], "C", None, False),
    ("Heights and distances", "The angle of elevation of the sun, when the length of the shadow of a tree is √3 "
     "times the height of the tree, is:", ["30°", "45°", "60°", "90°"], "A", None, True),
    ("Mirror images", "Select the correct mirror image of the given combination when the mirror is held at the "
     "right side (PQ) of the image.",
     ["img:apt13_a.png", "img:apt13_b.png", "img:apt13_c.png", "img:apt13_d.png"], "B", "apt13_q.png", True),
    ("General science", "Which of the following is the closest layer to the Earth's surface in which all weather "
     "occurs?", ["Mesosphere", "Troposphere", "Ionosphere", "Stratosphere"], "B", None, True),
    ("Number analogy", "Select the option that is related to the fifth number in the same way as the second number "
     "is related to the first number and the fourth number is related to the third number.  "
     "52 : 5 :: 100 : 7 :: 164 : ?", ["7", "8", "11", "9"], "D", None, True),
    ("Number series", "Select the term that will come in the place of ?  7, 11, 19, 31, ?, 67",
     ["43", "47", "51", "45"], "B", None, True),
    # KEY CORRECTED: the source key is B (5724). From GIVE = 5137 and BAT = 924: G=5, A=2, T=4, E=7,
    # so GATE = 5247, which is option C. HR to confirm.
    ("Coding-decoding", "If 'GIVE' is coded as 5137 and 'BAT' is coded as 924, how is 'GATE' coded?",
     ["5427", "5724", "5247", "2547"], "C", None, True),
    # Source options A and D are both "5 km" (kept as in the source; the key, 3 km, is not affected). HR to confirm.
    ("Boats and streams", "A man rows at 5 km/h in still water. If the river is running at 1 km/h, it takes him "
     "75 minutes to row to a place and back. How far is the place?",
     ["5 km", "3 km", "4 km", "5 km"], "B", None, False),
    ("Fractions", "A fraction between 2/5 and 4/9 is:", ["3/7", "2/3", "4/5", "1/2"], "A", None, True),
    ("Time and work", "Shyam can work at thrice the speed of Naresh. If together they can complete a work in "
     "32 days, in how many days can Naresh alone complete it?", ["120", "128", "124", "144"], "B", None, True),
    ("Coding-decoding", "If PEOPLE is coded as PLPOEE, how is TREND coded?",
     ["TNERD", "DNERT", "NDETR", "TRDNE"], "A", None, True),
    ("Mensuration", "By increasing the radius of a sphere by 50 percent, by how much will the area of its surface "
     "increase?", ["100%", "125%", "150%", "None of these"], "B", None, False),
    ("Boats and streams", "A man can row a boat at a speed of 20 km/h in still water. If the speed of the stream "
     "is 5 km/h, in what time can he row a distance of 75 km downstream?",
     ["1.5 hours", "2 hours", "2.5 hours", "3 hours"], "D", None, True),
    ("Clocks", "An accurate clock shows 8 o'clock in the morning. Through how many degrees will the hour hand turn "
     "when the clock shows 3 o'clock in the afternoon?", ["200°", "190°", "185°", "210°"], "D", None, True),
    ("Number series", "Look at the series 46, 44, 40, 38, 34, ... Which number should come next?",
     ["36", "32", "31", "30"], "B", None, True),
    ("Partnership", "A, B and C are partners. They have invested Rs. 35000, Rs. 25000 and Rs. 10000 respectively "
     "for the same period. If the total profit is Rs. 18000, find the share of A.",
     ["Rs. 9500", "Rs. 8000", "Rs. 9000", "Rs. 8500"], "C", None, True),
]
APT_SOURCE = "HR master (Apti Answer.docx)"
_IMG_DIR = Path(__file__).resolve().parent / "question_images" / "aptitude"


def _img(name):
    """Figure file -> data URI (the pages show question and option images from data: or https: links)."""
    return "data:image/png;base64," + base64.b64encode((_IMG_DIR / name).read_bytes()).decode()

# Options that refer to other options or to the whole list must keep their order.
_ORDER_BOUND = re.compile(r"(all|none) of the (above|these)|all these|both [a-d] and|cannot be established", re.I)


def _opts(texts):
    return [{"t": "", "img": _img(t[4:])} if t.startswith("img:") else {"t": t, "img": ""} for t in texts]


def _q(qid, section, topic, qtype, text, options, answer, shuffle, by):
    return {"qid": qid, "section": section, "topic": topic, "difficulty": "", "role": "All", "qtype": qtype,
            "question": text, "image": "", "options": _opts(options), "answer": answer, "marks": None,
            "shuffle_opts": shuffle, "active": True, "updated_by": by,
            "updatedAt": datetime.now(timezone.utc).isoformat()}


def _mcq(prefix, section, rows, by="HR master (PDF)"):
    out = []
    for i, (topic, text, options, key) in enumerate(rows, 1):
        shuffle = not any(_ORDER_BOUND.search(o) for o in options)
        out.append(_q(f"{prefix}{i:03d}", section, topic, "single", text, options, key, shuffle, by))
    return out


def build_bank(include_samples=True):
    """All questions as documents ready for db.put_question().
    include_samples is kept for compatibility: the real Aptitude paper replaced the placeholders."""
    bank = []
    for i, (topic, text, opts, key, image, shuffle) in enumerate(APTITUDE, 1):
        q = _q(f"APT{i:03d}", SEC_APT, topic, "single", text, opts, key, shuffle, APT_SOURCE)
        q["image"] = _img(image) if image else ""
        bank.append(q)
    for i, (text, direction, topic) in enumerate(MINDSET, 1):
        pts = "0,1,2,3" if direction == "fixed" else "3,2,1,0"
        bank.append(_q(f"MIND{i:03d}", SEC_MIND, f"{topic} - {direction}", "scale", text,
                       MINDSET_OPTIONS, pts, False, "HR master (PDF)"))
    bank += _mcq("GK", SEC_GK, [(None, t, o, k) for t, o, k in GK])
    bank += _mcq("MECH", SEC_MECH, MECHANICAL)
    bank += _mcq("ELEC", SEC_ELEC, ELECTRICAL)
    bank += _mcq("ELN", SEC_ELN, ELECTRONICS)
    for q in bank:
        q["topic"] = q["topic"] or "General Knowledge"
    return bank


def load_bank(db, include_samples=True, replace_samples=False):
    """Insert missing questions, and overwrite old placeholder questions (updated_by = "sample") that share a
    qid with a real one (APT001-APT005). Questions an admin uploaded or edited are never overwritten.
    With replace_samples, deactivate old generic sample questions (Q001..)."""
    have = {q["qid"]: q for q in db.questions()}
    added = 0
    for q in build_bank(include_samples):
        old = have.get(q["qid"])
        if old is None or (old.get("updated_by") == "sample" and q["updated_by"] != "sample"):
            db.put_question(q)
            added += 1
    if replace_samples:
        for qid, q in have.items():
            if q.get("updated_by") == "sample" and not qid.startswith("APT") and q.get("active"):
                q["active"] = False
                db.put_question(q)
    return added
