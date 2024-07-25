# THIRD SCHEDULE

[Regulations 6, 9(1) and 9(3)]
Technical Standards for Limited Payout Machine (Ref: GRA/TS-LPM/2024)
Introduction These technical standards are supplementary to and are not intended to derogate from any provisions in the Gambling Regulatory Authority Act (Act 9 of 2007 – 10 September 2007) and its subsidiary legislations. In the event of any inconsistency, the provisions in Gambling Regulatory Authority Act (Act 9 of 2007 – 10 September 2007) and its subsidiary legislations shall apply The intention of this part of GRA/TS-LPM/2024 is to place sufficient controls on software, hardware and operations to ensure that wagering is fair, safe, secure, reliable and auditable.
It is not the intention of this part of GRA/TS-LPM/2024 to unreasonably
a)
mandate a single solution or method of realizing an objective, b)
limit technology application of software, c)
limit creativity and variety of choice, d)
limit marketability, or e)
advantage any supplier or manufacturer of software.
Government Notices 2024 Alternative implementations to the requirements contained in this part of GRA/TS-LPM/2024 will be considered on a case-by-case basis by the GRA.
Situations or considerations that arise from evaluation of systems, which have not been addressed in this document (for example, owing to omissions or the use of new technology), will be resolved at the sole discretion of the GRA.
Government Notices 2024 CONTENTS SCOPE
GENERAL NOTES
DEFINITIONS AND ABBREVIATIONS 184 3.1 DEFINITIONS
3.2 ABBREVIATIONS
GENERAL REQUIREMENTS
4.1 DOCUMENTATION
4.2 ENCLOSURE CONSTRUCTION
4.3 ENCLOSURE IDENTIFICATION 4.4 ENCLOSURE SECURITY
4.5 ACCESS DETECTION SYSTEMS 4.6 LOGIC AREAS
ELECTRICAL REQUIREMENTS 5.1 GENERAL REQUIREMENTS
5.2 ELECTRO-MAGNETIC COMPATIBILITY (EMC) AND RADIO FREQUENCY INTERFERENCE (RFI)
5.3 ELECTOR-STATIC DISCHARGE (ESD) 204 5.4 POWER SUPPLY
COMPUTER AND PERIPHERAL HARDWARE REQUIREMENTS
6.1 RANDOM ACCESS MEMORY (RAM)
6.2 CRITICAL MEMORY REQUIREMENTS 206 6.3 PROGRAM MEMORY STORAGE REQUIREMENTS
6.4 PROGRAMMABLE LOGICAL ELEMENTS 6.5 CIRCUIT BOARDS
6.6 SWITCHES AND JUMPERS
6.7 COMMUNICATION
6.8 VIDEO MONITORS AND TOUCH SCREENS 208 6.9 PRINTERS (IF APPLICABLE)
TRANSACTION SYSTEM REQUIREMENTS
Government Notices 2024 7.1 COIN ACCEPTANCE SYSTEMS 7.2 COIN DISPENSING DEVICES
7.3 BILL ACCEPTOR SYSTEM
7.4 BILL VALIDATOR SYSTEM
7.5 ELECTRONIC FUNDS TRANSFER 7.6 CREDIT REDEMPTION
7.7 CASHOUT BY PRINTED TICKET SOFTWARE REQUIREMENTS 8.1 SOURCE CODE
8.2 CRITICAL MEMORY REQUIREMENTS 225 8.3 PROGRAM MEMORY STORAGE 8.4 RANDOM NUMBER SELECTION PROCESS 231 8.5 INFORMATION DISPLAY
8.6 PRESCRIBED DISPLAY FORMATS 8.7 METERING — AUDIT METERS AND DISPLAYS
8.8 METERING — PLAYER DISPLAYS 8.9 LABELLING…
OPERATIONAL REQUIREMENTS 9.1 ACCESS TO RESTRICTED FEATURES 245 9.2 SET-UP — DEVICE CONFIGURATION 245 9.3 SYSTEM SECURITY
9.4 MASTER RESET
9.5 DOOR OPEN PROCEDURES
9.6 DOOR CLOSE PROCEDURES
9.7 AUDIT MODE
9.8 DEMONSTRATION MODE
9.9 IDLE MODE
9.10 TEST OR SERVICE MODE
9.11 POWER SAVE MODE
9.12 MECHANICAL REELS AND WHEELS 9.13 VIDEO DISPLAYS
Government Notices 2024 9.14 ELECTRONIC FUNDS TRANSFER SYSTEM 9.15 PLAYER INPUT
GAME DESIGN REQUIREMENTS
10.1 GENERAL
10.2 RULES
10.3 GAME FAIRNESS OBJECTIVES 10.4 RESULT-DETERMINATION METHODOLOGIES 10.5 GAME FEATURES
10.6 METAMORPHIC FEATURES
10.7 CARD GAMES
10.8 BALL-DRAWING GAMES
10.9 ROULETTE WHEEL, SPINNING REELS, DICE ROLLING, COIN TOSSING GAMES.
10.10 MAXIMUM PRIZE
10.11 GAME PLAY
10.12 FEATURE GAMES
ARTWORK REQUIREMENTS
11.1 GENERAL
11.2 GAME-SPECIFIC ARTWORK
11.3 AWARDS LAYOUT
11.4 POSITIONING, SIZE, COLOUR AND SHAPE 11.5 WINNING PATTERNS
11.6 GAMBLE FEATURE
11.7 ARTWORK WORDING
SIGNIFICANT EVENTS REQUIREMENTS 12.1 GENERAL
12.2 LPM AND TERMINAL EVENTS 12.3 PLAYER AND STAFF CARDS (IF APPLICABLE) 314 CONNECTION WITH THE CENTRAL ELECTRONIC CONTROL SYSTEM FOR GAMING MACHINES (CEMS-GM)
13.1 INTERFACING COMPONENT
13.2 NETWORK AND COMMUNICATION
Government Notices 2024 13.3 DATA TRANSFER
Government Notices 2024 Scope This part of GRA/TS-LPM/2024 specifies the constructional and operational requirements for gambling equipment to be used in venues that have site licenses for limited payout machines (LPMs).
General notes Limited payout machine connection to a Local Monitoring and Control System will be reviewed in a case by case basis and may be authorized at the sole discretion of the GRA.
Definitions and abbreviations For the purposes of this document, the following definitions and abbreviations apply.
3.1 Definitions
3.1.1 attract mode information or graphics that relate to the game or games available on that machine that the limited payout machine (LPM) may display during the LPM’s idle mode
3.1.2 autoplay facility in a LPM that automatically plays the next game following the completion of the current game
Government Notices 2024 3.1.3 banknote acceptor bill acceptor bill validator note acceptor device that is fitted with photo-optic and other sensors (internal or external to the device) and that is used to accept and validate paper or plastic legal tender or coupons approved in that jurisdiction
NOTE Where reference is made to a "Bill acceptor system", this is intended to include all bill handling components, whereas "Bill validator system" refers to the validator unit and its sub-components, excluding other parts of the handling system.
3.1.4 bet means:
a) stake, or stake on behalf of another person; or b) expressly or impliedly, undertake, promise or agree to stake on behalf of another person, any money or money's worth on any event or contingency;
3.1.5 capping truncating situation where the amount added to the win meter from a single play within a game is less than either the monetary or credit value for the winning combination, or the sum of the monetary value or sum of the credit values for the winning combinations, from a single play
Government Notices 2024 within a game that is displayed to the player on the paytable
3.1.6 cash a) means money, in notes or coins, of Mauritius or in any other currency; and b) includes any cheque which is neither crossed nor made payable to order, whether in Mauritius currency or in any other currency;
3.1.7 cashout action initiated by a player when redeeming available credits from an LPM
NOTE This term is used whether the LPM pays credits from the hopper, by electronic transaction or by issuing a ticket.
3.1.8 coin dispensing device dump hopper dump hopper count function in the LPM whereby the entire contents of the CDD are counted out into the coin tray without affecting the revenue calculation
3.1.9 coin acceptance device
Government Notices 2024 coin input devices, together with the coin validator or comparator, photo-optic sensors (internal or external to the comparator), and any additional devices used to accept and validate a coin
3.1.10 coin acceptance system system that comprises the coin acceptance device and the associated software required to validate the physical input of coins and the conversion of these coins into credits.
3.1.11 coin dispensing device device, together with coin storage mechanism (for example, hopper or tubes), photo-optic and other sensors (internal or external to the device) and any other devices and pathways used to pay out coins to the player
3.1.12 critical data data contained in critical memory as follows:
a)
all metering required by this part of GRA/TS-
LPM/2024;
b)
LPM or game configuration data (or both);
c)
information that pertains to the last five games (including the current game, if incomplete);
d)
software state (the last normal state the LPM software was in before interruption);
e)
current credits; and f)
information regarding any significant events
Government Notices 2024 NOTE Information pertaining to the last five games is only required if applicable to that type of LPM.
3.1.13 critical memory memory locations for storing critical data
3.1.14 electronic funds transfer advanced funds transfer system whereby credits are transferred to or from a LPM by any means other than coins or tokens
3.1.15 equipment any hardware, software, firmware, flashware or any combination in whole or in part of these intended for use in gambling
3.1.16 error event set of operational conditions for a LPM that constitutes a deviation from the normal conditions or the conditions specified during a game, during idle mode or during data interchange with another LPM
3.1.17 feature activity within a game triggered by an outcome within that game
Government Notices 2024 NOTE Any additional free game, free spin of certain reels, or secondary choice necessary to complete a game is considered a feature.
3.1.18 gamble feature feature within a game that is only entered following a win, and which involves the risking of all or part of the result of that win
NOTE Gamble feature bets may incorporate a variety of symbols, player choices, or win chances.
3.1.19 gambling a)
means paying or staking consideration, directly or indirectly, on the outcome of something with a view to winning money when the outcome depends wholly or partly on chance; and b)
includes:
i. playing any casino game, gaming house game or on any gaming machine or limited payout machine;
ii. pool betting; and iii. betting, paying, or staking consideration on the outcome of any event or contingency;
3.1.20 idle mode state in which a LPM is powered up, but is not active in the execution of a game, a test routine, an audit, a
Government Notices 2024 calibration, or a data interchange with an external device
3.1.21 Inspector means a person employed as such by the Authority under section 14 (1) of the Gambling Regulatory Authority Act; and includes i.
any person authorised in writing by the Chief Executive under section 14(2) of the Gambling Regulatory Authority Act; and ii.
the Director-General or any officer under the Mauritius Revenue Authority Act, authorised in writing by the Director-General to act as inspector
3.1.22 legislation Gambling Regulatory Authority Act (Act 9 of 2007 –
10 September 2007)
3.1.23 limited payout machine means:
a)
an electromechanical machine;
b)
a virtual, multiplayer station or stand-alone roulette machine;
c)
or any other device, which complies with such technical standards as the Board may approve and which, on insertion of a coin, bank note, player card, electronic credit, token, or similar object or on payment of any other consideration, enables a person to play a game
Government Notices 2024 approved by the Authority, whereby the person, by reason of skill, or through an element of chance or both, receives electronic credits, tokens, jackpots or tickets that are exchangeable in return for prizes and that are limited to:
i. one opportunity or more to play a further game;
ii.electronic credits, tokens, jackpots or tickets for one or more cash prizes with a combined retail monetary value not exceeding MUR 10,000 or such other amount as may be prescribed; or iii.cash equivalent to the amount that the person inserts in the machine; “limited payout machine operator” means a person licensed to operate a limited payout machine;
3.1.24 logic area secure enclosure area that houses electronic components that have the potential to influence the operation of the host, the data controller unit, the bank controller or the LPM
3.1.25 master reset intentional memory clear of the random access memory (RAM) and other volatile memory of a LPM RAM
3.1.26 maximum prize maximum win that is permissible in terms of legislation applicable in Mauritius
Government Notices 2024
3.1.27 memory locations within the LPM for storing electronic data, and the data stored therein
3.1.28 metamorphic feature metamorphic game feature of a game or series of games that is not completely independent of play history
3.1.29 Local monitoring and control system local server, data controller unit, bank controller and communications interface to each gaming machine or LPM and the connections between them located at such place designated by the operator
3.1.30 multigame more than one game type offered by the gambling software on a single LPM
3.1.31 paytable list of winning combinations with their associated win amounts, rules of the game and explanations as to how a winning combination may be made up that is, or is capable of being, displayed to the player
Government Notices 2024 3.1.32 period meter soft meter meter implemented in software that is used in a similar way to the odometer (for example, "trip meter") on a car
NOTE This meter is used to record meter values since a given event (for example, coins and bills in since the last clearance).
3.1.33 return to player ratio of total winnings to the total turnover, expressed as a percentage
3.1.34 reprogrammable memory device type of on-chip memory storage device
3.1.35 secure area area within a LPM that may only be accessed by means of a key
3.1.36 software shell base software or the operating system software in which there is no game information
3.1.37 stake
Government Notices 2024 total monetary value of all bets or wagers put at risk to play a single game
3.1.38 static artwork artwork that is physically printed on, for example glass, plastics, and non-removable stickers, and that is displayed on the LPM to the player
3.1.39 test laboratory laboratory whose test results are accepted by GRA
3.1.40 token circular element with an indicated monetary value, excluding legal tender such as coins, that might be put into LPMs
3.1.41 tokenization situation where the insertion of one coin either gives rise to more than one credit being made available to the player, or where more than one coin is required to be inserted in the CAD for the player to receive one credit
3.1.42 turnover handle monetary value of the total of all cash or credits (or both) staked on game play
Government Notices 2024
3.1.43 win award prize number of credits or monetary value awarded to the player as a result of a winning combination or combinations at the end of a single play within a game
3.1.44 winning combination one or more winning patterns that result in credits being added to the total win meter, and the win display
3.1.45 winning pattern set of symbols that participates in a winning combination (including substitution)
3.1.46 winnings monetary value of the total of all coins or credits added to the total win meter and the win display during a game, as a result of any game outcome according to the game rules, resulting in credits being added to the total win meter and to the win display
3.1.47 significant event set of operational conditions over which the LPM shall be programmed to create an internal response and, where required, deactivate game play.
Government Notices 2024
NOTE A LPM might display this value in credits or in monetary value.
3.2 Abbreviations CAD Coin Acceptance Device CAS Coin Acceptance System CDD Coin Dispensing Device CEMS-
GM Central Electronic Monitoring System for Gaming Machines CPU Central Processing Unit CRC Cyclic Redundancy Check EFT electronic funds transfer EMC electromagnetic compatibility EMI electromagnetic interference EPROM erasable programmable read-only memory ESD Electro-Static Discharge G2S Game to System GRA Mauritius Gambling Regulatory Authority I/O input/output LAN local area network LPM limited payout machine MUR Mauritian rupees MUT Mauritius time PIN personal identification PLD programmable logic device RAM random access memory RFI Radio Frequency Interference
Government Notices 2024 RNG random number generator ROM read-only memory RTP return to player TL test laboratory WORM write-once read-many
General requirements 4.1 Documentation
Each LPM model shall have readily available and pertinent operating and service manuals.
The operating manual shall accurately depict the use of the LPM in its operating environment, and shall provide sufficient detail and be sufficiently clear in its wording and diagrams to enable the relevant personnel to understand the manual with minimal guidance.
 The service manual shall accurately depict the LPM that it is intended to cover, and shall provide sufficient detail and be sufficiently clear in its wording and diagrams to enable a competent person to perform repair and maintenance in a way that is conducive to the long-term reliability of the LPM.
Software documentation shall include an edit history providing details of all changes to code (what, why, who and when).
4.2 Enclosure construction
Government Notices 2024
The enclosure shall be of a sturdy construction with a locking system that resists the kind of unauthorized entry that the LPM is likely to be subjected to in a gambling venue. The enclosure shall be so designed to protect internal components from any external abuse to which the LPM is likely to be subjected in a gambling venue.
Areas of the enclosure that are accessible to players and staff shall be so constructed and so finished as not to create a safety hazard or create a risk of injury.
 All protuberances (for example, buttons and handles) on the enclosure that are accessible to players or staff, and all attachments to the enclosure (for example, labels and identification plates) shall be sufficiently robust to prevent their unauthorized removal.
Door support devices shall be of construction solid enough to prevent sagging of the door and any problems with door sensor alignment.
 Spilled liquid shall not be able to enter the logic area, the power supplies, or areas that contain wiring of voltage exceeding 32 V.
 Hinge centre pins, if used, shall not be able to be removed without leaving evidence of tampering 4.3 Enclosure identification
 The LPM shall have an identification plate made by metal or any equally resilient material, that bears the following information permanently affixed
Government Notices 2024 to the exterior of the enclosure by the manufacturer in a position that allows it to be read easily after the equipment has been installed:
a)
the name of the manufacturer;
b)
a unique serial number;
c)
Its model number ; and d)
the date of manufacture.
The serial number shall be marked or affixed in a permanent manner onto the interior of the LPM enclosure in a position that allows it to be read easily after the equipment has been installed.
Each external key switch of the gambling equipment enclosure, switches and player buttons shall be labelled or otherwise identified in the gambling device manual, either according to its function or to the series of events initiated by its activation. If a key lock initiates some kind of user activity other than simply unlocking a door, then its function shall be labelled (for example, if a key lock turns one way to enter audit mode, and turns the opposite way to enter cancel credit mode, then both directions shall be labelled accordingly) or clearly described in the LPM manual.
NOTE The LPM manual will contain a clear description of all external key switch functions.
4.4 Enclosure security
 All components of a LPM that do not form part of the player's input interface (for example, buttons) shall be stored within one or more secure areas of the LPM, with the exception of areas that have access to lighting only. Unauthorized access to a secure area by physical means shall be detectable.
This requirement does not apply to areas that only provide access to lighting components, such as top boxes or belly panels.
Government Notices 2024
Where holes, gaps or slots exist in the exterior of a secure area, there shall be sufficient protection to ensure that the insertion of foreign objects shall not compromise the security or safety of that secure area.
A secure area shall resist forced entry and shall retain evidence of attempts at such entry.
Access to a locked area "A" shall not be possible from another locked area "B" without the use of a key or other secure access device for locked area "A".
4.5 Access detection systems
  All access points shall have access detection sensors.
 When the door of the LPM is shut, it shall not be possible to insert any object into the LPM in such a way that the access detection sensor is disabled.
 The access detection system shall be secure against attempts to disable it or to interfere with its normal mode of operation. Cable runs and mountings for the logic area access sensors shall be securely protected.
 It shall not be possible to create a false alarm door open condition (for example, by bumping the door).
  If the access detection system is disconnected, the gambling equipment shall interpret this action as the door having been opened.
  The LPM shall deactivate game play upon the opening of a door but may immediately reactivate when the door is closed, unless it has noticed the changing of counters or insertion of coins while this door is open, which is deemed to be interference and precludes automatic reactivation
Government Notices 2024 unless the LPM was placed in test mode.
4.6 Logic areas
The following are the items of electronic componentry that shall be housed in one or more logic areas:
central processing units (CPUs) and other electronic components involved in the operation and calculation of game play (for example, game controller electronics, and components housing the game or system firmware program storage media);
electronics involved in the operation and calculation of game result determination;
electronics involved in the calculation of game display, and components housing display program storage media (passive display equipment exempted);
 communication controller electronics and components housing the communication program storage media; and  all reprogrammable memory devices that affect the game play function of the LPM.
 Communication, input/output (I/O) and display interfaces that do not significantly influence the operation of the gambling device may be excluded from the logic area.
 Logic areas shall be fitted with access detection systems that shall enable the software to detect whether the door to the logic area is open or closed, regardless of whether the mains power is switched on or off, or whether the LPM is on-line or off-line. It shall remain able to detect this event with the mains power off for at least 24 h.
If the logic door is opened more than once
Government Notices 2024 while the LPM is off-line or powered off, the LPM shall, for the purposes of event reporting, treat this as a single entry.
There shall be a facility for storing a logic door open event for at least 14 d.
Provision shall be made on the logic door such that a physical seal can be fitted which would be broken if the logic area was accessed.
 It shall not be possible (without a detailed technical knowledge of the machine) to reset the logic area door open state (without detection) when the logic door is open (for example, the access detection system shall not be able to be tampered with or replaced without leaving evidence that this has occurred).
 It shall not be possible to insert a device into the logic area that can disable the door open sensor of the logic area when the door is shut without such act being detected or leaving evidence of tampering.
 If the logic area consists of a board with no door as such, as the entire board can be removed and accessed, the security requirements for the logic doors extend to logic units (i.e. removal of the board is equivalent to opening the door).
 It shall not be possible to reset the logic area door open state, by either hardware or software means, if the logic door is still open.
 If the logic area is not located inside another secure area of the LPM, it shall possess a second means of physically securing the area by a lock in addition to the provision for fitting a seal.
 It shall not be possible to access the data bus, address bus, or control lines of any of the circuit boards without gaining access to a logic area.
Government Notices 2024 Electrical requirements 5.1 General Requirements
All connectors and wires shall be easily identifiable, both in the LPM itself and on the circuit diagrams in the manuals.
5.2 Electro-Magnetic Compatibility (EMC) and Radio Frequency Interference (RFI)
Electrical and mechanical parts and design principals of the LPM shall not subject a player to any physical hazards. The independent test laboratory does not make any findings with regard to Electro-Magnetic Compatibility (EMC) or Radio Frequency Interference
(RFI), as that is the responsibility of the manufacturer of the LPM, or those that purchase it. Such EMC and RFI testing may be required under separate statute, regulation, law, or act and should be researched accordingly by those parties who manufacture or purchase said LPM. The independent test laboratory does not test for, is not liable for, nor makes any findings related to these matters. However, during the course of testing, the independent test laboratory shall inspect for marks, symbols or compliance reports indicating that a gaming device has undergone product safety or other similar compliance testing by some other party Note: It is the manufacturer’s responsibility to submit EMC and RFI reports to the TL. These reports shall be listed in the Test Report issued by the TL
Government Notices 2024 5.3 Elector-Static Discharge (ESD)
The independent test laboratory shall perform certain tests to determine whether or not an Electro-
Static Discharge (ESD) impacts the integrity of a gaming device. ESD testing is intended to simulate techniques observed in the field that may be used in an attempt to disrupt the integrity of electronic gaming devices.
 The LPM shall comply with the following requirements related to ESD testing:
a) The Random Number Generator (RNG) and random selection process shall be impervious to influences from ESD; and b)
Protection against ESD requires that the gaming device’s conductive cabinet be earthed in such a way that static discharge energy shall not permanently damage or permanently impact the normal operation of the electronics or other components within the LPM. LPM’s may exhibit temporary disruption when subjected to a significant external ESD with a severity level of 27kV air discharge. The LPM shall exhibit a capacity to recover and complete any interrupted play without loss or corruption of any control information or critical data following any temporary disruption.
5.4 Power supply  All ratings of fuses shall be clearly stated on or near the fuse holder, and switches on the power supply shall clearly indicate in a permanent manner the on and off positions.
  The LPM shall be able to operate from a 230 V,
Government Notices 2024 50 Hz main power source, which might deviate 10 % above and below nominal voltage and 1 % above and below nominal frequency.
Where the LPM enclosure contains more than one power switch, each switch shall be so marked in a permanent manner to indicate clearly to which board or component it applies.
The LPM shall not be dependent on an uninterruptible power supply to meet the conformance or redundancy requirements of this standard.
6. Computer and peripheral hardware requirements
6.1 Random access memory (RAM)
   LPM RAM data storage shall be capable of reliably preserving its memory contents for at least 14 d with the mains power switched off.
   It shall not be possible to reset the LPM until the battery capacity has increased above the 14 d capacity limit, either by recharging or replacement of the battery. If a rechargeable battery is used, the power source shall be capable of recharging the battery to its full capacity within 24 h.
  RAM clears of the LPM shall not be possible except by accessing the logic area.
  In an LPM, batteries shall be secured and
Government Notices 2024 connected to the boards that contain RAM such that the batteries cannot be easily disconnected.
6.2 Critical memory requirements
Manufacturers shall ensure that critical data are recorded in at least two physically separate and distinct hardware devices (which may be of the same type).
These devices shall be capable of being reliably updated at every critical memory change.
6.3 Program memory storage requirements  All ROMs (for example, EPROMs, CD-ROMs and PLDs) shall be clearly marked to identify the software and the revision level of the information stored in the devices.
 All EPROMs (and PLDs that have erasure windows) shall be fitted with covers over their erasure windows.
  EPROMs that contain any settings or programs that have the potential to cause the LPM to fail to comply with this part of GRA/TS-LPM/2024 or with legislation shall not be contained within the LPM. This includes EPROMs that have a range of parameters that are used for setting up the device.
6.4 Programmable logical elements
Government Notices 2024 All programmable logic elements that incorporate read-inhibit fuses shall be programmed to prevent unauthorized reading or copying of these elements.
6.5 Circuit boards
Patch wires and track cuts may be present, but shall be documented in the service manual in an appropriate manner.
6.6 Switches and jumpers
If switches or jumpers that have the potential to cause the LPM not to comply with this part of GRA/TS-
LPM/2024, or with legislation, are present, then setting them in a manner that would result in non-compliance shall cause the LPM to enter "Tilt" mode. As long as the switch or jumper is set in this manner, it shall not be possible to reset the LPM.
All switches and jumpers that have the potential to affect the communications or operational characteristics of the LPM shall be documented for evaluation by the test laboratory.
6.7 Communication  Where multiple LPMs communicate over a single multi-drop transmission medium, each LPM shall operate at an accurate and consistent baud rate, which shall ensure consistently accurate and error free communication (over and above the error checking and correction requirement).
Government Notices 2024
Gambling equipment communication interfaces shall not present a hazard.
 Ports for communication cabling shall be clearly and permanently labelled according to their function.
 Ports for communication cabling (other than external ports used exclusively for auditing) shall be located within a secure area to prevent unauthorized access to the ports and to the attached cables.
 Where any data (for example, credits, metering information, activation or de-activation commands, information that pertains to a game outcome and error events) are transferred between a LPM and an external device an error detection and correction system shall be supported.
The means of communication shall be designed and implemented to automatically, continuously and timeously ensure that all data is accurate and reliable.
a) The measure of accuracy shall be an error rate of 0,1 % or less.
b) The measure of reliability shall be a data failure rate of 0,1 % or less 6.8 Video monitors and touch screens
Where fitted, video monitors shall not present a hazard.
6.9 Printers (if applicable)
Government Notices 2024
If a LPM is equipped with a printer, the printer shall be located in a secure area other than the logic area.
 The printer paper shall be easily replaced without any need to access the logic area of the LPM.
Instructions for the loading of printer paper shall be given in the operating manual.
 The software shall register and react to any printer fault conditions and shall allow the machine to complete the printing of the current ticket and then pause printing and display appropriate on-screen messages.
Transaction System Requirements
7.1 Coin acceptance systems  Coin comparators shall be permitted in a limited payout LPM.
  Each coin inserted shall register the actual MUR and cents value or the number of credits on the player’s credit meter or bet meter. If registered directly as credits, the conversion rate shall be clearly stated or be easily discernible from the LPM.
  During periods when the gambling equipment is inoperable for any reason, all coins shall either be prevented from being inserted, or be rejected.
  The coin input system shall have means by
Government Notices 2024 which it can detect or logically deduce (or both) when potential cheating is in progress.
In games where tokenization is used, each valid coin inserted shall register a number of credits that are clearly stated on the machine artwork, video or other form of information display.
 The coin acceptance system (CAS) shall be able to a) not have its coin path easily altered from the outside of the LPM without leaving evidence of physical modification, b) deliver an accepted coin to the correct area of the gambling equipment, c) credit the customer's credit balance with the appropriate MUR and cents value or number of credits for each accepted coin, and to return all other coins to the coin tray, and d) detect and prevent attempted fraud.
The software shall direct coins to either the CDD or to the coin drop box. The "CDD full" detector shall be continually monitored to determine whether a change in diverter status is required. If the state of the detector changes, the diverter shall operate as soon as possible after the state change without causing a disruption of coin flow, or creating a coin jam.
 Diverter operations shall be dependent only on CDD sensor status, not software counters. If a software counter is used, it shall be used in conjunction with a mechanical sensor, which shall override the software
Government Notices 2024 counter.
Coin validation shall be electronically based and be so designed as to ensure that each coin inserted and accepted as valid by the LPM is added to the credit meter and that it updates all appropriate meters.
7.2 Coin dispensing devices  The CDD shall have detection devices to enable the LPM to interpret and act upon conditions when the CDD is empty or when the CDD malfunctions.
  The CDD shall be resistant to manipulation such as by the insertion of foreign objects into the output path.
  If a LPM can be operated with the use of coins and is fitted with a CDD, it shall be located in a suitably secured area within the LPM.
  If the LPM does not issue clear instructions on the steps necessary either to perform a CDD refill or to reset the fault when a "CDD jam/empty" error message or equivalent wording is displayed, then these instructions shall be clearly set out in the operator manual.
  If power to the CDD is removed, the CDD should not dispense extra coins. In this case if additional coins are dispensed, this shall only be acceptable as long as this extra payout is not reflected on the meters of a LPM, and therefore does not affect
Government Notices 2024 the collection of taxes.
A LPM shall not permit a cashout to be performed during any of the following conditions:
a) during game play;
b) while the LPM is in demonstration, test or audit mode; and c) while the LPM is in a fault condition that requires manual activation.
NOTE Manual reactivation implies that the LPM is reactivated for game play before the cashout is permitted.
If the value of the prize, when added to the player's current credits, exceeds the "maximum credit" setting in the LPM, the value of the prize shall be dispensed directly from the CDD or a handpay shall be initiated.
 The design and construction materials of a CDD shall be of an acceptable quality and the CDD shall require no adjustments for at least the manufacturer's recommended maintenance period.
7.3 Bill acceptor system   The banknote acceptor device shall perform a self-test at each power up. In the event of a self-test failure, the banknote acceptor shall automatically disable itself (i.e. enter banknote reject state) until the error state has been cleared.
 If burning materials enter a banknote acceptor, the only degradation permitted is for the acceptor to
Government Notices 2024 reject all banknotes. Entering a state where either incorrect banknotes are accepted, or correct banknotes are accepted but not credited to the customer, is not acceptable.
If liquids are spilled into a banknote acceptor, the only degradation permitted is for the acceptor to reject all banknotes. Entering a state where either incorrect banknotes are accepted, or correct banknotes are accepted but not credited to the customer, is not acceptable.
Any interconnecting cable or plug (or both)
relative to the banknote acceptor shall have some form of strain relief. Knots in the cables when passing through holes in the cabinet or housing are not an acceptable means for achieving such strain relief.
 Interconnecting cables from the banknote acceptor device to the LPM shall not be exposed external to the LPM or readily accessible to unauthorized staff.
 The banknote storage area (for example, receptacle) shall be attached to the LPM in such a manner that it cannot be easily removed by physical force. It may be located within the LPM or attached to the base on which the LPM is positioned.
The relevant jurisdiction may grant dispensation for this requirement if it can be demonstrated that an external banknote acceptor has at least the same degree of security as one located inside
Government Notices 2024 the LPM. Areas of security that should be examined when considering such a dispensation are:
physical strength of the attached banknote acceptor device; and position and type of fixings (for example, screws, nuts, and bolts).
The designated path which banknotes traverse and associated handling devices shall be designed so that they resist jams and do not impair travel during insertion, acceptance, depositing or expulsion of banknotes.
 The designated path which banknotes traverse and associated handling devices shall be of solid construction.
 Any access to the banknote acceptor components shall disable the LPM from game play until such time as the access has been cleared.
 Any LPM that has both a coin and a banknote acceptor is required to include a number of security features as follows:
access to the coin drop box shall not give access to the banknote storage area;
access to the banknote storage area shall not give access to the coin drop box; and the LPM shall be able to cater for simultaneous input of banknotes and coins.
NOTE The rejection of either or both is acceptable.
Government Notices 2024  All points in the banknote path shall be easily accessible to allow for inspection and clearance by service personnel once valid access is gained to the area in which the banknote acceptor is housed. Actions intended to be carried out by persons other than licensed technicians shall not require the use of tools.
The banknote acceptor shall be easily removed for inspection by service personnel.
 Access to banknote acceptor components and banknote storage areas shall be secured by means of key lock. Access doors for both areas shall be fitted with "door open/close" sensors (use of the main door sensor for access to banknote acceptor components is acceptable).
 An LPM that contains a banknote acceptor device shall maintain sufficient metering to be able to report the following:
the total monetary value of banknotes accepted (banknote money in);
the number or value of banknotes accepted for each banknote denomination; and the individual MUR value of each of the last five banknotes accepted.
NOTE These meters are master meters, i.e. to be cleared only on master reset of the LPM.
 An LPM with a banknote acceptor installed shall comply with the hardware requirements of this part of GRA/TS-LPM/2024, including specifically
Government Notices 2024 electrical safety and radio interference regulations.
LPMs which have been previously approved to which banknote acceptors are to be added, shall be retested for compliance with these requirements. Where previous test reports have been supplied, new certification shall be obtained with an LPM submitted for test installed with the banknote acceptor and all other modifications.
For example, specific tests that may require additional testing before re-certification are a) electrostatic discharge, b) power surges, c) radio frequency interference, and d) EMI.
Any access required to clear a banknote jam shall not give access to the banknote storage area, except if the jam occurs inside the banknote storage area.
 The keys that open the locks on the banknote storage door shall be different from the standard outer door or banknote outer door. They may be the same as the coin drop box door keys.
 The banknote acceptor device shall have a banknote storage area (for example, receptacle) full sensor. This shall be indicated on the LPM. The banknote acceptor shall disable itself when full but game play may continue.
7.4 Bill validator system  It shall not be possible to successfully disable
Government Notices 2024 any validation feature and thus register any counterfeit banknote as a valid banknote.
Acceptor devices shall incorporate sophisticated detection methods to validate banknotes by suitable evaluation methods.
 Banknote acceptors shall be factory set only; it shall not be possible to access or conduct maintenance or adjustments in the field, other than the selection of banknotes and limits, or changing of approved EPROMs or downloading of approved software.
The adjustment of the tolerance level for accepting banknotes of varying quality, or the alteration of any of the possible checking procedures is prohibited in the field. If a banknote acceptor has multiple tolerance levels, the ability to switch to lower levels shall be disabled.
If the banknote acceptor only accepts banknotes in a particular direction, orientation or with a particular side facing up, there shall be sufficient instructions on the LPM artwork to clearly indicate this to the player. A label with a symbolic sign of the banknote orientation attached near the banknote entry point is considered to be the best method of complying with this requirement.
 The LPM may have a facility where the banknote acceptor operation can be disabled or enabled by means of an action not available to the player, for example, audit mode or LPM cabinet access. In the
Government Notices 2024 instance of the banknote acceptor being disabled, the LPM can still be played using coin input.
A LPM shall not register credits as the result of banknote input until the banknote has passed the point where it is possible to be rejected by the acceptor or to be withdrawn.
All invalid banknotes shall be rejected and returned to the player.
 Under no circumstances may credits be lost if banknotes are input during game play.
 All acceptance devices shall be able to detect the entry of valid banknotes and provide a method to enable the LPM software to interpret and act appropriately upon a valid or invalid input (for example, the insertion of counterfeit banknotes).
 The LPM shall be able to detect a banknote jam that has occurred.
 A banknote acceptor device shall be implemented with a means to enable or disable particular value banknotes. The procedure for setting acceptable banknote values shall be by access to a secure area of the LPM. If permanent artwork is used to display the acceptable denominations, the latter method, which requires attending to each LPM, is preferred.
 The acceptance device(s)
shall be electronically based and configured to ensure that it
Government Notices 2024 only accepts valid banknotes of legal tender or coupons approved for that jurisdiction and rejects all others.
 An acceptance device shall include a mechanism which prohibits the input of any banknotes, or alternatively, rejects all banknotes entered, during periods when the LPM is inoperable or deactivated for any reason.
The LPM, if configured for a banknote acceptor device, shall not activate the banknote acceptor if any part of the banknote acceptor that relates to the validation process, or to delivery of the banknote to the storage area, is missing.
 All accepted banknotes shall be deposited into the secure banknote storage area.
 A banknote acceptor receptacle full condition need not disable the LPM but shall disable banknote input.
In the case of LPMs that support banknote acceptors that implicitly implement tokenization of the LPM, the following requirements apply to this tokenization aspect:
each valid banknote inserted shall register the actual MUR value or the correct number of credits for the current game. If registered directly as credits, the conversion rate shall be clearly stated on the LPM; and
the LPMs shall ensure that all banknotes accepted shall correctly increment the player’s balance (LPM or account as the case may be) and relevant
Government Notices 2024 meters in all circumstances. This includes but is not limited to cases of power failure, door open, coin tilt, audit mode entry or any other form of deactivation of the LPM.
 If banknote input messages received from the banknote acceptor are to be maintained in the memory of a LPM for a period of time without being added to the player’s credit balance, the storage of these messages shall be maintained in, and comply with the critical memory requirements. The LPM shall be able to recover these messages whenever it restarts, especially after a power failure or similar event.
 The banknote acceptor device shall employ a reliable means of transmitting credit values to the LPM.
Pulse stream interface or serial communication without error detection and correction are not considered to be reliable communication methods.
 The banknote input system shall be constructed in a manner that protects against vandalism, abuse or fraudulent activity. As a guide, the following might be tested:
ability to prevent manipulation by the insertion of foreign objects into the banknote input system;
ability to prevent easy alteration to the banknote path from the exterior of the LPM without leaving evidence of physical modification of the device; and ability to deliver a banknote to the banknote storage area receptacle.
 An alarm shall be raised for any of the
Government Notices 2024 following banknote acceptor specific conditions, unless done by staff authorized to do so and in accordance with an approved procedure:
opening of the banknote acceptor area outer door (if separate from the LPM main door); or opening of the banknote storage area door.
7.5 Electronic funds transfer
If cards that employ a form of electronic storage of data are to be used, the TL shall be satisfied with all aspects of security. Some of the major concerns include the following:
prevention of illegal or accidental alteration of data;
protection from loss of data;
recovery of information relating to damaged or lost storage devices (for example, cards);
 accuracy of read and write operations;
 protection from fraudulent duplication of card information or credit balances;
 maintenance of all EFT transactions in a system log;
 recovery of all EFT transactions after failure of the system; and  correct updating to the storage media and to the system of all electronic funds transactions.
 If EFT is used for gambling against a player account, no bet may exceed the available balance of an account.
 The LPM card reader shall not accept an illicit card or a card that is not authorized for use.
Government Notices 2024 7.6 Credit redemption
If a player attempts to collect available credits, and the total coin value of those credits is less than the maximum CDD pay amount, the LPM shall dispense the equivalent value in coins from the CD  If a player attempts to collect available credits, and the total coin value of those credits exceeds the maximum CDD pay amount, or if after a CDD pay the player attempts to collect any residual credits (for example, in a tokenized game), the LPM shall generate a validated ticket for cash redemption, or initiate a funds transfer to an appropriate player account, or automatically lock-up and go into a handpay or cancel credit, whereby the player is given the option either to receive a cancelled credit or to cancel the cancel credit and play out the remaining credits.
 Whenever credits are redeemed by a player, the number of credits paid out shall be clearly displayed (collect display) and shall be correspondingly removed from the credit display. In addition the monetary value of the amount redeemed may be displayed.
 When there are "odd credits", or residual credits (i.e. less than the CDD base coin) in the player balance and a collect is attempted on a LPM with a CDD, the LPM shall pay out the balance as if it were a
"large credit balance" (for example, by cash ticket or cancelled credit)
instead of from the CDD.
Alternatively, if a LPM does not have this function, or
Government Notices 2024 if this function is disabled, there shall be a clear message on the LPM in a prominent position, and in a font large enough to be easily read at a distance of three meters, that states that "This gambling device does not pay out any credit amount less than <value>" (insert appropriate value in the message), or equivalent wording.
7.7 Cashout by printed ticket
A valid ticket shall contain the following information:
the name of the licensed venue;
the unique LPM identification number;
the current date;
 the time of day;
 the value of the credit in numbers and words;
 the unique identifying number of the ticket voucher;
and  the validation (checksum) number, QR Code or bar code
QR Codes, Barcodes or other form of machine readable markings on a voucher shall have enough redundancy and error checking to ensure that 99,9 % of all misreads are flagged as an error.
 Ticket voucher printing, as a method of credit redemption, is only permissible where the LPM is linked to a system or cash control system which allows validation of the printed ticket at a cashier station.
Where a payout is by ticket voucher printed by the gambling equipment, the gambling equipment shall be
Government Notices 2024 capable of printing a ticket voucher for all credits owed to the player at the completion of each game.
A ticket request shall be rejected by the system if the device that generates the ticket security feature is not able to issue such a feature and the system shall initiate the appropriate error handling procedure.
NOTE A security feature includes any mark, attribute or element (for example, a ticket number) that is added or attached to the ticket in order to allow the ticket to be validated.
Software requirements  Source code 8.1.1 Verification
   All program source codes for LPMs shall be made available for examination by the TL.
   The party that submits software shall provide the means to demonstrate, or otherwise prove to the satisfaction of the TL, that the source code supplied compiles to the same executable code as contained in the firmware program store of the LPM submitted for certification.
   When compiled, all source code supplied to the TL shall generate object code that is exactly the same as that installed in the LPM. The TL shall verify that the program or source code modules comply with the
Government Notices 2024 requirements of this document.
8.2 Critical memory requirements 8.2.1 Critical memory Critical memory shall store all critical data.
8.2.2 Maintenance
8.2.2.1 To cater for disruptions that occur during the update process of critical memory, at any point in time during an update there shall be sufficient information to allow the software to fully recover from such disruptions without loss of critical data.
8.2.2.2 The result of the critical memory validation shall be stored and kept always up to date (i.e.
shall be updated after every instance of critical memory change).
8.2.2.3 A validity check of critical data memory shall be undertaken at least before a game play.
8.2.2.4 When meters in critical memory are being updated, the software shall ensure that errors in one copy of the meter readings are not propagated to other good copies.
Government Notices 2024 8.2.3 Detection of corruption
 Any failure of a validity check shall be classed as either recoverable memory corruption, if at least one copy of critical memory is established to be good, or unrecoverable memory corruption.
A validity check of LPM critical memory shall be undertaken at least after every restart of the device or transaction of significance (for example, logic door closed, door closed, parameter change or reconfiguration). After a device restart (for example, power off and on), the device shall complete its validity check of the critical memory by performing a comparison check of all logical copies of critical memory.
8.2.4 Recovery   If the LPM is so designed that after an uncorrectable memory corruption it is possible to view all logical copies of meters, the LPM shall highlight which of these figures are expected to be good as opposed to those that might be corrupted.
 An unrecoverable memory corruption shall result in a RAM error.
 If an unrecoverable memory corruption occurs, it shall require a master reset.
  If validity checking of critical memory
Government Notices 2024 information fails, and data memory remains operational, the software could recover critical memory information in order to continue game play. This option has the following implications:
all logical copies of critical memory shall be recreated using the good logical critical memory as a source; and the device shall verify that the recreation of the critical memory was successful before attempting to identify any permanent physical memory failure. If such permanent memory failure is determined, the device shall enter the unrecoverable memory corruption sequence.
8.3 Program memory storage 8.3.1 Labelling All program storage media shall be uniquely labelled, identifying the following:
the program name (and the software shell name, if applicable);
the name of the manufacturer;
the development number or the variation;
 the version number;
 the type and size of media; and  if applicable, the location in the LPM (if critical).
8.3.2 Write-once read-many
(WORM) memory 8.3.2.1 A WORM (for example, CD-ROM) used as a program or fixed data storage device shall be written
Government Notices 2024 such that only the actual program and data required are written to the WORM.
8.3.2.2 The operational software shall provide an integrity check method to verify that there are no additional or missing program or data records or files on the WORM.
8.3.2.3 There shall be an ability to conduct an integrity check independent of the device’s operational software to verify that there are no additional or missing program or data records or files on the WORM (for example, inserting a CD-ROM in another PC which then conducts a full signature check and directory search check over the CD-ROM space).
8.3.3 Reprogrammable memory
If a reprogrammable memory device is irreversibly configured at the hardware level as a readonly device (for example, the write line is cut off), it shall be treated for all purposes as an EPROM.
 A reprogrammable memory program storage device shall be protected from unauthorized modification. Modification shall only be permitted once the TL and the GRA (or both) are satisfied with the appropriate security measures (for example, if a high voltage chip that allows modification of the reprogrammable memory devices is installed on the printed circuit board (PCB)). The method of securing the reprogrammable storage device shall be verified by
Government Notices 2024 the TL and certified by the GRA on a case-by-case basis.
Before the termination of any programming operation on reprogrammable memory, each byte programmed shall be verified by a program comparison controlled by the programming device.
Only the actual program and fixed data required shall be written to the reprogrammable memory device.
 Jumpers or similar devices can be used to enable or disable a reprogrammable memory, erasure or writing to reprogrammable memory provided there is a feedback signal to the software so that the setting of the jumper position can be recorded or appropriately acted upon. If a jumper or switch is set to "Write", then the LPM shall not be able to enter "Play" mode. These jumpers shall be located within the logic area of the LPM.
 All reprogrammable memory devices shall be housed in a secure area.
8.3.4 Read or write storage
 A read or write storage device (for example, disk or tape) used for storage of program or fixed data shall be written in such a way that only the actual program and fixed data required by the program are written to the storage device.
 The operational software shall provide an
Government Notices 2024 integrity check method to verify that there are no additional or missing program or fixed data records or files on the storage device.
There shall be an ability to conduct an integrity check independent of the device’s operational software to verify that there are no additional or missing program or data records or files on the storage device.
All methods of integrity checking shall have the ability to identify files or records that contain variable data and exclude them from the signature calculation.
8.3.5 ROM program storage
All unused areas of ROM shall be written with the inverse of the erased state, which for most EPROMs are zero bits (00 hex), rather than one bits (FF hex).
8.3.6.1 All non-critical memory RAM shall be checked for corruption at each power up.
8.3.6.2 All devices that contain program memory or critical memory shall be validated by software. This validation may include self-checking by specific devices with internal programs. RAM and program storage device space that is not critical to LPM security need not be validated.
8.3.6.3 Memory that does not change dynamically (for example, EPROM) shall be validated by the LPM at
Government Notices 2024 least every time the hardware is reset (for example, at power on), the software is reset (where this is possible)
or after a type 4 significant event. Any type 4 error should be unlocked by the defined GRA procedures.
NOTE The fact that the LPM activates normally is deemed to be proof that validation was successful.
8.3.6.4 If a validity check of the software fails, it is understood that this means that the LPM cannot function as intended, in which case it shall disable itself immediately.
NOTE This excludes transaction devices that do not influence the game results.
8.3.6.5 The integrity of the operation of the device shall be protected from nefarious or accidental use of the unused portions of the program memory storage media.
8.4 Random number selection process 8.4.1 General
8.4.1.1 The RNG shall be contained in the LPM logic Area. The outcome of a gambling game shall only be determined in the logic area of an LPM. The critical memory of a LPM shall only be contained in the logic area of the LPM.
8.4.1.2 The method of random number generation can be software-based, hardware-based or a combination of
Government Notices 2024 both.
8.4.1.3 If a software-based RNG is used, the choice of algorithm is at the discretion of the supplier of equipment.
8.4.1.4 If, for any reason, the background RNG activity is interrupted (for example, in the case of LPM power down), it shall not be possible for the next input variable(s) for the RNG to be duplicated (i.e. in different LPMs). The method of generating the next input variables under these circumstances shall be evaluated by the TL.
8.4.1.5 RNG tests that might be applied include the following:
a) the chi-square test;
b) the equi-distribution (frequency) test;
c) the gap test;
d) the poker test;
e) the coupon collector’s test;
f) the permutation test;
g) the run test (patterns of occurrences shall not be recurrent);
h) the spectral test;
i) the serial correlation test potency and degree of serial correlation (outcomes shall be independent from the previous game); and j) a test on subsequences.
8.4.2 Requirements
Government Notices 2024 Game software shall generate random symbols from an RNG that uses a mapping algorithm. The fundamental requirement is that the use of an RNG shall result in the selection of game symbols or the production of game outcomes that can be proven to ensure that a) the output of the symbols from the RNG is not predictable, b) any outcome derived from the RNG is uniformly distributed, c) any mappings to convert random numbers into game symbols are linear, and the distribution of the mapped symbols is identical to the distribution of the unmapped random number from which they were derived, d) the mapped random number sequence shall demonstrate that they are statistically random when subject to the same statistical tests for randomness specified for the base RNG, and e) the game outcomes which are derived from either a combination of mapped symbols or directly from the unmapped random numbers shall have the same distribution and probability of occurrence as the game that the machine implements. In particular, poker games shall have the same first hand distribution and probability as hands dealt from a randomly shuffled deck of cards; spinning reel games shall have the same outcome probabilities and outcome distribution as the physical model upon which the game is based, and so on.
8.4.3 Background RNG activity 8.4.3.1 The mapping of numbers directly from the RNG output or through a scaling algorithm shall not
Government Notices 2024 influence a symbol to occur with a probability not equal to its statistical expectation.
8.4.3.2 If a random number with a range shorter than that provided by the RNG is required for some purpose within the LPM, the method of rescaling, i.e.
converting the number to the lower range, shall be so designed that all numbers within the lower range are equally probable. Following a low probability game outcome (for example, a major prize win, or a particular graphic game result presentation), where that game outcome is represented by only one RNG value or a small number of RNG values, it is important that subsequent game play on that machine is unpredictable. That is, the machine does not subsequently go through one defined sequence of game outcomes, or one of only a few possible sequences of game outcomes. In such implementations the period of the RNG shall be much greater than its range.
8.4.3.3 Requirements for background RNG activity are as follows:
the RNG shall be cycled continuously between games; and when a game feature is initiated, random numbers for that feature shall be selected from the RNG.
NOTE The game software does not determine the outcome of a play (critical to the game result) or gamble feature until after all player options that pertain to the play or gamble feature have been made.
Government Notices 2024
8.4.3.4 Seeding of the RNG is subject to the following requirements:
a) the method of seed generation shall ensure that the same sequence of random numbers is never used in more than one device at the same time;
b) the "next" game outcome is not able to be predicted;
and c) seeding and reseeding shall be kept to an absolute minimum.
8.4.3.5 If a particular random number selected is outside the range of equi-distribution of rescaling values, it is permissible to discard that random number and select the next in sequence for the purpose of rescaling.
8.5 Information display 8.5.1 Display methodology
External displays employed in communicating the results of games shall be certified on a case-by-case basis by the GRA.
 Language Support:
All information technologies must provide support for the English language. Specifically, all display technologies and software must support the ISO/IEC 10646 character set.
 Symbols of virtual reel games (video) shall
Government Notices 2024 appear to the player in the same arrangement according to the reel strips. The order of the reel’s symbols displayed to the player shall not be manipulated or rearranged.
8.5.2 Recovery
In the event of a non-destructive fault or failure, deactivation or interruption, the LPM shall be able to recover with no loss to the player or of critical data. An error-catching routine shall exist that prevents the LPM from displaying a win amount that exceeds the maximum payout displayed on the paytable.
8.5.3 Last game information 8.5.3.1 All LPMs shall be capable of storing and displaying last game data for at least the five most recently played games.
8.5.3.2 The following information on the last game played (the game before the current game) shall be retrievable:
the type of game played;
the award table used;
display card values, reels in position, or other game status information;
 the total number of credits or monetary value at the start of the game (less credits bet);
 the total number of credits or monetary value played;
 the player choices (if any) involved in the game outcome;
Government Notices 2024 the total number of credits or monetary value associated with the award that result from the last play
(win);
the total number of credits or monetary value added after the last game;
the total number of credits or monetary value collected or cancelled after the last game; and  a display of the result of feature games following the last game display.
8.5.3.3 In the case of a stepper motor LPM, this means spinning the reels to the final resting point at the completion of the game and illuminating or flashing any lights or other indicators that were illuminated or flashing at the end of that game. The wheels, lights and display shall be returned to their original states when the viewing of the last game replay is completed.
8.5.3.4 In the case of spinning reel games, the LPM shall display at least the final resting place of the reels, the options (play lines or number of coins selected (or both)) and an indication of winnings, in a way similar to that originally shown to the player.
8.5.3.5 In the case of keno and bingo games, all of the balls drawn, the selections made by the player and the final result shall be displayed in a way similar to that originally shown to the player.
8.5.3.6 In the case of card games, all cards dealt in a game shall be shown on the screen. In the case of poker or any other game with a hold or discard strategy, it is
Government Notices 2024 necessary to show the symbols and cards held and those discarded.
8.6 Prescribed display formats 8.6.1 If dates and times are displayed, they shall be displayed in a consistent in 24-hour format i.e.
dd.mm.yyyy:hh:mm:ss.
8.6.2 Field separators within times shall be colons ( : )
or full stops ( . ). Time of day shall be given as MUT.
8.7 Metering- Audit Meters and Displays 8.7.1 Unless otherwise specified in legislation, the value displayed by the meter may be in either credits or in monetary values (i.e. Mauritian rupees (MUR) and cents) as long as the units used are clearly shown near to the meter or display
8.7.2 The "total bet" is a required soft meter defined as the total value of all credits bet. In the case of multigame LPMs, this meter is also required and a separate value shall be maintained for each configured game on the LPM.
8.7.3 The "total win" is a required soft meter defined as the total value of all credits won. In the case of multigame LPMs this meter is also required and shall be maintained for each configured game on the LPM.
8.7.4 The "total coin box drop" is a required soft meter defined as the total value of coins or tokens to
Government Notices 2024 the coin box drop of the LPM. An additional period meter is required in audit mode, to be reset following each clearance of the coin drop storage area.
The "total bill drop" is a required soft meter defined as the total value of all bills entered into the bill acceptor connected to the LPM. An additional period meter is required in audit mode, to be reset following each clearance of the bill storage area.
 The "total games played" is a required soft meter defined as the total number of games started and completed on the LPM. The units shall be in games. In the case of multigame LPMs this meter is also required and shall be maintained for each configured game on the LPM.
The "total hand pay" is a required soft meter defined as the total value of all hand pays, including hand pays less than one coin or token, hand pays greater than the CDD limit. It is a required soft meter and shall be designated on all reports or displays as
"Total Hand Pays.
The "total cash in" meter is defined as the total value of all cash entered into the LPM (including amounts transferred from a card in an EFT environment). It shall be designated on all reports or displays as "Total Cash In". Separate meters for "cash",
"EFT transactions" and "tickets/vouchers" that are added to derive the "total cash in" amount are acceptable.
Government Notices 2024
The "total cash out" meter is defined as the total value of all cash paid out of the LPM (including hand pays, printed tickets and vouchers and amounts transferred to a card in an EFT environment). It shall be designated on all reports or displays as "Total Cash Out". Separate meters for "cash" "EFT transactions" and "tickets/vouchers" that are added to derive the
"total cash out" amount are acceptable.
 The "total EFT in" meter is defined as the total value of all credits transferred from a card to a LPM in an EFT environment. If the LPM has EFT functionality, this shall be designated on all reports or displays as
"Total EFT In". If the LPM does not support EFT, this meter is not required.
 The "total EFT out" meter is defined as the total value of all credits transferred to a card from a LPM in an EFT environment.
 If the LPM has EFT functionality, this shall be designated on all reports or displays as "Total EFT Out". If the LPM does not support EFT, this meter is not required.
 The "last five bills in" display shall enable the LPM to display, in audit mode, the MUR value of each of the last five bills entered into the bill acceptor. The bills shall be listed in the order they were entered, with the most recently entered bill listed first.
Government Notices 2024  When a meter, of any type, reaches its maximum value, it shall automatically revert (i.e.
"wrap round") to zero and subsequently continue counting (from zero) in the normal way.
 The LPM shall have a function that enables the display of all metered information retained. It is not mandatory that metering information be displayed on the LPM from which the information originates. The information may be displayed on an external device or on a computer (or on both) to which the LPM has communicated such information.
8.8 Metering — Player displays
A LPM shall be able to display the information given to the player (as applicable to either "EFT" or
"non-EFT" environments). Note that this does not prevent more than one piece of information being presented on the same display unit, provided that the associated artwork is not deemed to be misleading.
 The "credit display" shall display the current number of credits available to the player under the heading "Credits". This display shall be updated immediately after each bet is made and at the end of the game, when it shall be increased by the value displayed by the "Win" display. It is acceptable to additionally display the MUR value if desired.
 The "bet display" shall display the cumulative total number of credits bet by the player during the
Government Notices 2024 current game to the player under the heading "Bet".
This display shall be updated at the start of each game.
It is acceptable to additionally display the equivalent MUR value if desired.
The
"win display" shall display the (cumulative) number of credits won for each win won by the player during a single game (and therefore the prize that has been won at the completion of each game)
to the player under the heading "Win". This display shall be updated at the occurrence of each new win, and at the start of each game. It is acceptable to additionally display the equivalent MUR value if desired
The "collect display" shall display the number of credits collected from the LPM by the player under the heading "Collect" or "Paid". This display shall be updated each time the player collects credits from the LPM (whether by CDD, hand pay, printed ticket or voucher, or EFT card) and at the start of each game. It is permissible to display, in addition to the credit amount, the equivalent MUR value, if desired.
 Player displays may be incremented or decremented (for example, stepped) to the value of the actual meter for visual effect. However, the internal storage of these displays shall be immediately added to (not incremented or decremented over a period of time).
 The number of credits collected shall be subtracted from the player's credit display.
Government Notices 2024
The value of the win display shall only be added to the player’s credit display.
The player's credit display shall always be prominently displayed in all modes except audit, configuration and test modes. During game play in second screen bonus features, the player’s credit amount does not need to be displayed, provided that the player is not required to bet additional credits during the feature.
 The player’s credit display shall have sufficient digits to allow the display of at least twice the credit value of the maximum prize. Tokenization and denomination configurable parameter options shall not permit credit values that are greater than the credit to be displayed.
Whenever credits are bet (for example, at the commencement of the game or in the event of additional wagers during a game) the number of credits bet shall be immediately subtracted from the player’s credit display and displayed on the bet display.
 It is mandatory for a multigame LPM to show the monetary value of the player's available credits on the game select screen. The monetary value of the player's available credits may also be shown on each game play screen in addition to the player's available credits for that game. This requirement is optional for a single game machine.
Government Notices 2024
If the current MUR amount is not an even multiple of the tokenization factor for a game or if the credit amount has a fractional component, the credits displayed for that game may be displayed and played as a truncated amount (i.e. fractional part removed).
However, the fractional credit information shall be made available to the player when the truncated credit balance is zero or on the game select screen.
 At least the following displays shall be able to be shown separately for each game offered on a multigame LPM:
total of all credits bet; and total of all credits won.
 Prize determination shall be clearly specified on the exterior of the device, or easily accessible to the player, and be exclusively a consequence of the outcome of a computer based RNG in conjunction with the prevailing payout table and rules of the game.
 There shall be a game selection screen where the full amount of the player’s credit balance is displayed either in MUR and cents or in credits.
 Only credits taken as wins by the player or automatically credited by the LPM shall be added to the
"Win" meter.
When residual credits are played off, credits bet shall be added to the "Total bet" meter.
Government Notices 2024
When residual credits are played off, and if any credits are won, the value of the win shall be added to the "Win" meter and shall either
increment the player’s credit meter, or
be automatically dispensed, and the value of the coin(s) added to the "Coins out" meter.
 The value of every prize (at end of game) shall be added to the credit display.
8.9 Labelling All non-mandatory, retrievable electronic statistics or other information shall be suitably labelled.
Operational requirements
Access to restricted features Access to the following restricted features of gambling equipment shall be regulated by at least a key switch, or by key-based access to the inside of the machine cabinet:
auditing information;
statistical information;
test functions; and  any other features deemed by the GRA to be restricted.
 Set-up — Device configuration
9.2.1 Configuration of variables
Government Notices 2024 A variable required to be set during device configuration or set-up shall not be able to be changed except following a valid memory clearance, unless able to be changed by some other secure method
A LPM shall not be able to be operated unless all configuration variables are set. A device may be configured remotely or by direct access by means of an approved mechanism.
 If memory becomes corrupted, a LPM shall not assume default values and recommence gambling operation unless the assumed values have been configured by an approved mechanism.
 A gamble feature bet option shall only be enabled or disabled in setup mode and the appropriate configuration change significant event shall be generated.
9.2.2 Device enrolment
There shall be no configurable parameters on an LPM.
9.2.3 Reconfiguration 9.2.3.1 The LPM may be reconfigured to modify only the following parameters, but only by a secure approved method:
the mapping of random numbers to cards or symbols;
the game or sets of games approved for play;
denomination and tokenization; and  the paytable.
Government Notices 2024
9.2.3.2 All configuration settings required for the proper operation of the LPM shall be entered before the LPM can enter "Play" mode. If all configuration settings required have not been entered, the LPM shall detect this condition and remain disabled.
System security
The set of games offered to the player for selection, or their paytables, may be changed only by a secure approved method. No changes to the set of games offered to the player for selection (or to their paytables)
are permitted while there are credits on the player’s credit meter or while a game is in progress.
NOTE The intention is to prevent any modification to the selection of games offered, or to their paytables, as the result of player history. The player may switch between any games offered without terminating the session.
 Gambling equipment shall disable all player inputs and suspend all gambling functions while any of its secure area doors are opened or remain open.
LPMs shall not have any functions or parameters adjustable by or through any separate computer, input device or input codes, except for the following:
the adjustment of features that do not affect functionality in any way;
the downloading in an authorized manner of any software, data or operational parameter; and
Government Notices 2024 an approved configuration (set-up) mode.
In general, the reactivation of a LPM that has been deactivated shall require manual intervention by the gambling venue operator or the system operator. The following exceptions apply:
if a door open event occurs other than a logic door open, the LPM may reactivate automatically when the door is eventually closed;
if the personal identification number (PIN) retry limit is exceeded for a player’s account card, the LPM shall remain deactivated until the card is removed; and if the power supply to a LPM fails, the LPM is deactivated as a matter of course. It is permitted for the LPM to automatically reactivate itself unless it determines that there was a configuration or software change while the power was down, in which case the LPM shall remain deactivated until manually reactivated.
NOTE The venue operator may choose to require manual reactivation in all cases.
 If a LPM loses communication with its site data logger, the LPM shall disable itself.
 Where a LPM is unable to operate without the loss of any information (for example, metering, transactions or significant events) it shall immediately disable any further game play.
Master reset
Government Notices 2024
Following the initiation of a master reset procedure (using an approved RAM clear method), the game program shall execute a routine which initializes each and every bit in RAM to the default state.
 It shall not be possible to reset any critical RAM without first accessing the logic area.
 The default reel position or game display after a master reset shall not be a winning combination on any selectable line. The default game display upon entering game play mode shall also be a non-winning game.
NOTE The selection of a specific "default" combination that is displayed after every reset is acceptable, as long as it is a non-winning combination (i.e. it need not be selected at random).
A configuration setting that is required to be entered during set-up mode immediately following a master reset shall not be able to be changed after the machine leaves set-up mode.
 Door open procedures The following procedures shall be performed on the occurrence of any door open any software state prior to door opening shall be saved;
any game play shall be saved in its current incomplete condition;
if mechanical reels are spinning prior to the door
Government Notices 2024 opening, the reels shall continue spinning after the door is closed;
NOTE There should not be a false impression created that the game achieved a result while the door was open, or just prior to the door being opened;
credit input shall be disabled (may be re-enabled for the duration of a credit input test or CDD test);
the machine shall clearly indicate that the door has opened and game play is not possible;
if in CDD payout, the CDD shall be turned off and the brake applied (may be re-enabled for the duration of a CDD test);
 all player inputs that can affect a play in progress shall be disabled (unless used in door open or test mode); and  cashout of any kind to players shall be disabled.
Door close procedures When any door is closed the software shall return to the condition prior to when the first door open state occurred, except when the LPM detects that there has been a configuration or software change. This means that  a message or other indication stating that the door has closed, or other indication (i.e. such as the disappearance of a message or indication stating that the door was opened) shall be displayed; this may be for a preset period or until the next game play,  any relevant player inputs shall be re-enabled,  the alarm shall be turned off, and any incomplete game play when the event occurred shall recommence from the beginning of the play or from the point at which interruption occurred and conclude
Government Notices 2024 normally, using the data that were saved previously.
Audit mode
It shall always be possible to enter audit mode when the LPM is in idle mode.
 The device shall not be playable while auditing information is being displayed on the device  It is not mandatory that auditing information be displayed on the device from which the information originates. The information may be displayed on an external device or on a computer (or on both) to which the LPM has communicated such information  It is preferred that all non-game specific player displays (for example, credit display, win display, bet display and collect display) are displayed in the same position for all games.
 Audit mode shall include as a minimum, the following items:
display of all electronic meter and display information;
last game replay;
display of LPM identification; and  display of software or game identification (or both).
 Demonstration mode  Demonstration mode (where implemented)
Government Notices 2024 may only be entered into by means of an approved secure method evaluated by the TL and approved by the GRA, and only while the main door is open, and the LPM is on-line to a data controller unit or bank controller.
While the LPM is operating in the demonstration mode, there shall be clear notification that the LPM is in that mode (for example, by tower light signal or onscreen message) and the main door of the LPM shall be open at all times.
 If soft meters are incremented in the demonstration mode, such credits shall be automatically cancelled upon the change of the LPM from demonstration mode to game-play mode.
 A LPM in demonstration mode shall not be capable of being used as an off-line LPM. Some suggested implementations which might help prevent such illegal activity are:
not to allow coins to be entered into the LPM (i.e.
lockout) except in accordance with approved coin test procedures;
not to allow any coins out for credits in the LPM except in accordance with approved CDD test procedures;
to provide a spot on a touch screen or to interpret a button (for example, service) that shall credit the LPM with a number of coins;
 if a "ticket" cashout is allowed, to clearly mark the
Government Notices 2024 ticket that is printed as a non-valid ticket including a nonvalid serial number (for example, all zeroes or nines);
and if the main door is closed, to let the LPM immediately exit demonstration mode and return to game-play mode.
Idle mode
While the LPM is in idle mode, if there are credits showing on the credit display, the following shall remain on view until the next play:
the bet display for the last play;
the final reel stop positions, card values, etc. for the last game play; and  the win display from the last play (unless a payout has occurred since completion of the last game play, and the
"win" display has been used as a "collect" display).
Multigame LPMs may have a "Game Select" mode entered from "Idle" mode where the above information is not required to be displayed. If "Game select" mode is entered, it is necessary to display all of the information above when the same game is selected again.
 During idle mode, if a payout has occurred since the completion of the last game play, the collect display that represents the payout shall be displayed. If multiple payouts have occurred since the last play, the collect display of the last payout only shall be displayed. Additionally, the cumulative payout amount
Government Notices 2024 may be displayed.
Test or service mode
While the LPM is operating in the test mode, there shall be clear notification that the LPM is in that mode (for example, by tower light signal or on-screen message).
 Opening the main cabinet door of the LPM may automatically place the LPM in a service or test mode.
A diagnostics test mode may also be entered by means of an appropriate instruction from an attendant during an "Audit" mode access.
 If there are any test-mode states which cannot be automatically cancelled by closing the door, (for example, if it is first necessary to manually set a switch)
or exit from the "Audit" mode (if that was the method of entry to the "Test" mode), the action necessary shall be indicated on the machine and in the relevant manuals.
 Test games, if implemented, shall not increment any meters, other than a temporary onscreen credit display, only be available after entering a specific test game mode within door open mode, and be clearly indicated as not in normal game play mode.
 The following information shall be accessible in test mode if not available in audit mode:
Government Notices 2024 the revision number for game (and if applicable, base)
software in the machine;
set-up and configuration data; and the expected return to player (RTP).
 If a CDD test is implemented that does not require the door securing access to the CDD to be opened, no meters that are used to calculate revenue shall be affected.
Power save mode
If a LPM has a "Power save" mode it shall only be activated when the LPM has been idle for a period of time not less than 5 min, or when LPM is in a disabled state.
 For the purposes of this subclause, a LPM shall be defined as being "idle" if, for the nominated duration, it does not have any key switch activated (for example, accessing "Audit" mode), does not have any door open, has no credits on the player prize display yet to be transferred to the player’s credit display,  has not had any coins or banknotes input,  has not had its touch screen touched,  has not had any button pressed,  does not have any fault condition, or  does not have any electronic funds transfer or credit transfer to or from the LPM pending.
Government Notices 2024 NOTE 1 Power save mode should be capable of being enabled or disabled by staff by means of set-up mode.
NOTE 2 Power save mode may be activated manually (i.e.
by means of an auxiliary power switch or key switch) and in this case the conditions listed above are void.
While in "Power save" mode, power may be removed from the coin diverter, incandescent display, monitor and all fluorescent lights. Critical security functions of the LPM shall still be performed.
 The LPM shall exit from "Power save" mode and return to the normal display mode immediately upon it ceasing to be "idle" (if not using a manual power save implementation).
 Mechanical reels and wheels  Microprocessor-controlled reels (for example, stepper motor reels) shall automatically re-spin to the last legally obtained play-mode result when the play mode is re-entered (for example, the main door is closed, power is restored, audit mode is exited, or a fault condition cleared).
  Reel bounce and float shall be prevented when a spinning reel is being stopped.
 Each microprocessor-controlled reel shall spin at least one revolution per play unless stopped by player intervention as provided for in the rules of the game.
Government Notices 2024
 A reel or wheel assembly shall be so designed that the spin of each reel is not obstructed by any other component.
 Microprocessor-controlled reels shall be monitored to detect malfunctions such as a reel that is jammed, or is not spinning freely, or has failed to stop, or any attempt to manipulate their final resting position.
 The control of electromechanically controlled display devices, such as spinning wheels and roulette wheels, shall be sufficient to enable the system to detect a malfunction or an attempt to interfere with the correct operation of that device. This may also be achieved by a last game recall facility.
 Reel assemblies shall have a clearly identifiable reference point at which the start of the strip symbol artwork is located.
 Reel assemblies shall be so constructed that winning symbol combinations match up with the pay lines.
 Video displays  An attract mode may be used, as long as the information required while in idle mode is displayed after the attract mode has completed its cycle.
 If the display is over-written by the paytable,
Government Notices 2024 on restoration of the game screen the same display, that shows the winning combination resulting from the last game played, shall be suitably highlighted.
Screen save functions are subject to the following constraints:
any screen save function shall only be activated when there are no credits on the machine;
if a fault condition exists on the machine when the program enters the screen save function, the nature of the fault shall be displayed, otherwise the machine shall exit the screen save; and the screen save mode shall cease upon the occurrence of any of the following:
 the activation of an input device;
 any door opening; or  an error event condition.
 Touch screens, if used, shall comply with the following:
touch screens, which are accessed by the player, shall be resistant to scratching from conditions likely to occur during normal use;
touch screens shall be accurate, and once calibrated shall maintain that accuracy for at least the manufacturer’s recommended maintenance period;
touch screens shall be designed and installed such that static build-up is minimized to a level that ensures no humanly perceptible static is discharged through a grounded player that touches the screen;
 LPMs that employ touch screens shall have a recalibrating facility that may be either manual or
Government Notices 2024 automatic, but in any case shall not require access to a logic area;
touch screen selected input shall always be interpreted accurately and acted upon in accordance with the description of the choice (indicated on the screen) made by the player;
if the opening of the LPM door is found to affect touch screen calibration and recalibration is carried out with the door open, there shall be in place means to ensure that the recalibration is correct when the door is closed (for example, two sets of calibrations one for door open and one for door closed);
touch screen button icons shall be sufficiently separated to reduce chances of the wrong icon being selected due to incorrect calibration or parallax errors;
and  all buttons and touch points shall be documented.
Electronic funds transfer system A LPM shall retain a card used for EFT gambling within the card reading device, once inserted, except if an amount debited from the card is placed directly on the credit meter and no further transactions are required from the card (for example, updating of account balance or credit out). The LPM shall not release the card until one of the following conditions is met:
 a player has requested a collect of remaining credits and all updating of account records or information (or both) has been successfully completed;
 a player has a zero credit balance and all updating of account records or information (or both) has been
Government Notices 2024 successfully completed;
an invalid card event condition has been cleared by an approved method; or power or communications failure (except that, if conditions (a) and (b) are met, the LPM may release the card after successfully completing the updating of account records or information, or both).
Player input
The player's selected input shall be interpreted correctly and acted upon in accordance with the description of the choice as indicated on the labelling artwork or display.
 A LPM shall not be affected by the simultaneous or sequential activation of the various inputs.
 In regard to multi-line games, each additional line that is brought into play by the wagering of a further credit or credits shall be clearly so indicated by the game that the player is in no doubt as to which lines are in play.
 In the case of multi-line games, the winning play line(s) shall be clearly highlighted to the player. This may be accomplished by drawing a line over the symbols on the play line(s) or flashing of winning symbols and line selection box (or both). Where there are wins on multiple lines, alternative indication (for example, alternate flashing of winning patterns) may be
Government Notices 2024 given.
Game design requirements
General
Games that have a component of strategic skill (for example, draw poker and blackjack) shall comply with the following requirements:
the actual player return for a typical strategy, based upon the information available to the player in the game rules, shall not be less than the theoretical RTP;
any strategy advice or automatic holds shall be fair and not misleading to the player and shall not represent a poor choice;
the player shall be able to override the automatic hold;
and  the automatic hold strategy shall be used in calculating the RTP of the game.
The presentation of mapped symbols or artwork shall not alter or be modified during play, except in cases of animation during a play or as a part of the game rules, which shall be clearly described on the artwork, otherwise this constitutes a different game.
 A machine shall not have any faults present, or be in any test, metering, door open or lockup mode, etc., for a game to begin.
 Games that involve player physical dexterity (for example, hand and eye coordination) shall return
Government Notices 2024 at least the minimum RTP without adaptive strategies.
For example, the size of a target area shall be independent of results previously achieved.
Credits bet may come from the credits that the player has available to bet or from the number of coins inserted.
 The game may not be considered to be completed until all the appropriate meters for the game have been updated. It is permissible to update the credit meter before the completion of play provided that critical memory is updated when the credit meter is updated.
 If multigames are implemented, there shall be a method available so that it is possible to disable and enable individual games on multigame LPMs. If it is not possible to accomplish individual game enable and disable, the entire machine shall be capable of being enabled or disabled.
 Rules A game shall follow a constant set of rules and shall at no time deviate from those rules. A rule change constitutes a different game, although variations to the maximum number of credits bet per game or lines per game (or both) are permitted. This requirement does not preclude implementations of games with multiple parts or features provided that the rules are clear to the player.
Government Notices 2024
Game fairness objectives
Each time a game element (base, primary, feature, bonus or free) is played, there shall be a chance of obtaining any of the results displayed on the appropriate paytable of that game.
 Events of chance within the games shall be independent of (i.e. not correlated with) any other events within the game or any other events within previous games, except as provided by the rules of the game (for example, for metamorphic games).
The intent of the objectives is to ensure that, where applicable, the probability distribution of each event within a game is as it appears to the player, is represented to the player, and could reasonably be inferred by the player.
NOTE This requirement does not prohibit the use of virtual reels.
 LPMs shall not cheat, mislead or unfairly disadvantage players.
 The player shall be advised as to the frequency of the shuffling of cards (for example, by wording in the artwork or on the display screen).
 Game fairness objectives for games such as horse, car, animal racing, golf or football and virtual
Government Notices 2024 reality games shall be assessed on a case-by-case basis by applying the general game fairness objectives.
 Capping of awards shall not be permitted.
 Result-determination methodologies  In the case of any LPM, result determination for each individual play within a game shall
be for all attainable combinations of the mapped symbol set (except for random awards),
be clearly specified on the exterior of the gambling equipment (or in a way readily available to the player and clearly apparent),
be a consequence of one of the result determination methodologies described in this clause,  have a theoretical RTP not less than that specified in legislation, and  ensure that the maximum prize is not greater than that specified in legislation.
  If a game's theoretical return cannot be reasonably calculated, the manufacturer shall provide the TL with sufficient documentation that will allow the TL to determine an approximate theoretical RTP which shall be not less than the minimum RTP specified in legislation.
 The minimum RTP shall be met when playing at the lowest end of a non-linear paytable (for example, if a game is continuously played at a minimum bet level for its total game cycle and the theoretical RTP is lower
Government Notices 2024 than the minimum RTP specified in legislation, then the game is unacceptable). This example also extends to games such as keno where the continuous playing of any spot combination results in a theoretical RTP lower than the minimum RTP specified in legislation.
The result in game play can be determined only by pure chance.
 The LPM shall not have any means of manipulation that can affect the probabilities of random event outcomes during game play.
 Events of chance within games shall not be influenced, affected, controlled or determined by anything other than (in conjunction with the prevailing payout table) numerical values obtained in an approved way from the certified RNG.
 If the player's skill can influence the final outcome of the game, the game shall provide appropriate strategies for selection and holding of elements of the game (such as reels and cards) which, if followed exactly, shall ensure that the theoretical minimum RTP shall be not less than that defined in the appropriate legislation.
 At the start of each game play, the method by which all random behaviour is derived during the game shall be fully determined and frozen.
 Game features
Government Notices 2024
If a feature activity is provided in which the player has to wager credits, the player shall be given a choice whether to enter the feature activity or not. A player who elects not to enter the feature activity shall be positioned at the beginning of the primary game.
 A game may offer random awards, provided that the award value complies with that specified by legislation.
 Initial entry to a feature activity shall be conditional upon an immediately preceding occurrence of a winning event in the primary game.
 Metamorphic features  Where allowed by the GRA, features that are not completely independent of play history (i.e. that are metamorphic) shall display clearly to the player which game rules apply to the current game state, display to the player sufficient information to indicate the current status towards the triggering of the next metamorphosis of the game (for example, if the game collects tokens towards a feature, the number of tokens missing or the total number required to trigger the metamorphosis shall be indicated along with the number of tokens collected at that point), not adjust the likelihood of a metamorphosis occurring, based on the history of prizes obtained in previous games (i.e. games shall not adapt their theoretical RTP based on past payouts), and
Government Notices 2024 not be misleading. If a game's metamorphosis is triggered after accruing a certain number of tokens or combination of tokens of different kinds, the probability of obtaining such tokens shall not deteriorate as the game progresses (for example, for identical tokens the last few tokens needed shall not be more difficult to obtain than the previous tokens of that kind).
 The game's player return over the cycle of both the metamorphic and non-metamorphic part of the game shall comply with the minimum RTP as specified by legislation.
 Any accumulated metamorphic game tokens shall not be lost during a full reconfiguration if the game that includes the tokens is still available after the full reconfiguration.
 The maximum prize paid out by the game over the cycle of both the metamorphic and nonmetamorphic parts of the game shall not exceed that specified in legislation.
 If a metamorphic feature game requires extra credits to be wagered and the game accumulates all winnings (from the trigger and the feature) to a player win display (rather than directly to the player's credit display), the game shall provide a means where winnings on the player win display can be bet (by means of the credit display) to allow for instances where the player has an insufficient
Government Notices 2024 credit balance to complete the feature, and transfer all credits on the player win display to the player credit display upon completion of the feature.
The inclusion of metamorphic features in a game shall not cause the RTP of the overall game to lessen to a value below that of the base game.
 If the player is allowed to wager at less than the available optimum strategy during a metamorphic game feature, the manufacturer shall provide evidence that this option shall not reduce the overall player return for that game below the minimum theoretical RTP as specified by legislation.
 Card games The consequences for games that depict cards being drawn from a pack are as follows:
at the start of each game or hand, cards shall be drawn fairly from a randomly shuffled pack that consists of the full set of cards applicable to the game depicted;
once removed from the pack, cards shall not be returned to the pack except as provided by the rules of the game depicted;
the pack shall not be reshuffled except as provided by the rules of the game depicted;
 as cards are removed from the pack, they shall be immediately used as directed by the rules of the game (i.e. they shall not be discarded owing to adaptive behaviour by the LPM); and  it is permitted to reshuffle the remainder of the deck
Government Notices 2024 between draws during a single game.
10.8 Ball-drawing games The consequences for games that depict balls being drawn from a barrel (for example, bingo) are as follows:
at the start of each game only balls applicable to the game shall be depicted;
once removed from the barrel, balls shall not be returned to the barrel except as provided by the rules of the game depicted;
the barrel shall not be remixed except as provided by the rules of the game depicted; and  as balls are drawn from the barrel, they shall be immediately used as directed by the rules of the game (i.e. they shall not be discarded owing to adaptive behaviour by the LPM).
10.9 Roulette Wheel, Spinning Reels, Dice Rolling, Coin Tossing Games)
10.9.1 In the case of games that depict or involve the spinning of reels (such as slot machines or poker machines), the spinning of wheels (such as roulette), the rolling of dice,  the tossing of coins, or  other similar depictions, the requirements in 10.9.2 to 10.9.5 (inclusive) shall apply.
10.9.2 If virtual reels that map to physical reels are used, each of the reel stops of the virtual reel strip shall have the same probability of occurring (i.e. if the virtual
Government Notices 2024 reel consists of n positions, the probability of occurrence of each position shall be 1/n). Symbols of the physical reel shall appear to the player in the same arrangement as would the corresponding symbols of the virtual reel (i.e. it shall not be possible to determine by observing the symbols displayed on the machine that the physical reels are used instead of virtual reels). This observation extends to all symbols visible to the player.
Accordingly, mapped symbols shall have identical sequences of preceding and following symbols (if these symbols are visible to the player) on both the physical and virtual reel strip.
 The behaviour of each reel, wheel, dice, coin etc., shall be independent of (i.e. uncorrelated with) all other reels, wheels, dice, coins, etc.
 The behaviour of each reel, wheel, dice, coin etc., shall be independent of (i.e. uncorrelated with) its previous behaviour.
 For each wheel, dice, coin, etc. depicted, the probability of any one face appearing shall be as for the actual physical device (for example, 1/20 for a 20 wheel; 1/6 for a 6 faced dice; and 1/2 for a coin).
Maximum prize The maximum prize paid out by a LPM shall be as specified in legislation and shall be displayed on the LPM.
Government Notices 2024 Game play 10.11.1. Game initiation
10.11.1.1 An LPM shall only initiate game play after credits have been registered, after the player has nominated the number of credits to bet on that game, and after the player presses a "play" button (or similar input, for example, a touch screen), or  after the player has inserted the maximum bet.
10.11.1.2 Where the above items are combined, such as "auto-play" buttons, or where pressing the
"play" button causes a default number of credits to be selected, such facilities should be acceptable, provided that these functions are clearly explained in game instructions (for example, on button artwork).
10.11.1.3 If an autoplay mode is incorporated, it shall be possible to turn this mode on or off at any time during game play.
10.11.2. Game completion The game is considered completed when the player cannot continue play activity without committing additional credits from the credit meter or CAD, and has no credits at risk.
10.11.3 Multigame machines
10.11.3.1 The methodology employed by a player
Government Notices 2024 to select and discard a particular game for play on a multigame LPM shall be clearly explained to the player on the LPM, and be easily followed. The LPM shall clearly inform the player of all games available at that time and offer them for selection.
10.11.3.2 It shall not be possible to start a new game before the current play is completed and all relevant meters and displays have been updated (including features and other options of the game)
unless the action to start a new game terminates the current play in an orderly manner.
10.11.3.3 Machines that offer multiple games shall at all times indicate to the player which game has been selected for play or is being played. The player shall not be forced to play a game just by selecting that game.
10.11.4 Tokenization
10.11.4.1 Devices that implement tokenization shall ensure that if a sequence of higher value coins is entered, no credits shall be lost even if there is a power failure of the gambling equipment before all of the credits are incremented to the player's balance.
10.11.4.2 Tokenization and denomination configurable parameter options shall never allow the maximum prize value set by legislation to be exceeded.
10.12 Feature games
Government Notices 2024 In all cases, except for gamble features, the number of credits bet on feature games shall be added to the total bet meter regardless of whether they are bet from the credits won in the base game or not, and shall be subtracted from the player's credit display.
If a base game can be followed by feature games, the credits won at the end of each feature shall be added to the player's win display and to the total win meter maximum prize value set by legislation.
Artwork requirements
General
11.1.1 This clause is mainly applicable to spinning reel games. However, some parts of this clause are also applicable to draw poker, bingo, and other game types.
The rules given apply to reel strips (physical or video), belly panel and top panel artwork (physical or video implementation) and, to a limited extent, to screen and display artwork. The layout of the reels display window is not specified.
11.1.2 Reel strips shall have a reel number.
11.1.3 The manufacturer's logos or copyright messages may be visible, but in a discreet manner.
11.1.4 By making a submission to a jurisdiction for evaluation, the manufacturer, supplier and operator of gambling equipment indemnifies the relevant
Government Notices 2024 jurisdiction, its duly appointed testing agents, the government of the jurisdiction and the state of any claim by any party for breach of copyright, trademark, or registered name or design which may arise from the distribution of literature (such as rules of play) or operation of approved gambling equipment.
11.1.5 Artwork graphics shall not in any way or form be indecent or offensive.
11.1.6 These requirements refer to all forms of artwork (i.e. anything that appears on the top panel, belly panel, buttons, on the area surrounding the display, and on the display itself). The combination of all relevant messages appearing anywhere on the artwork shall comply with these requirements.
11.1.7 The artwork requirements apply equally to artwork displayed in physical form and in virtual form (for example, on a video display, as a holograph image and on a liquid crystal display (LCD) or similar display).
11.1.8 Where both multiplier instructions and tabulated prizes are displayed on artwork, there shall be no confusion possible as to whether the multiplier applies to the tabulated prizes or not.
11.1.9 The outcome of each game shall be displayed for a reasonable length of time.
11.1.10 If any game instructions are on the video screen only, they shall be accessible and visible
Government Notices 2024 without the need for credits to be inserted or staked. This requirement does not apply during game play except where specific instructions might be required to proceed to the next stage of the game.
11.1.11 If the artwork contains game instructions specifying a top award, it shall be possible to win this amount from a single game (including features or other game options). For example, if the artwork states that MUR 500 is the top award for a game it shall be possible to win MUR 500 on that game.
11.1.12 The functions of all buttons (in normal game mode) shall be clearly indicated, preferably on the button itself.
11.1.13 Customized artwork that makes use of stickers shall use stickers that do not shrink or peel with time or heat. Where possible, stickers shall be applied on the back of the artwork glass, to avoid intentional removal. Stickers applied to other parts of the LPM shall not be easily removed. Stickers shall comply with the part number requirement, however where size limitations occur, the part number may be affixed to the sticker backing or surroundings.
11.1.14 If different versions of the artwork require a cutout or a window (for example, a card reader), each modification shall be submitted for testing and certification.
11.1.15 The name of the game being played shall
Government Notices 2024 be clearly visible to the player.
11.1.16 The coin or token denomination of the machine shall be clearly visible at all times, preferably near the coin slot. If the machine uses tokens or tokenization, the number of credits registered for each token or coin respectively shall also be displayed.
11.1.17 All game instructions shall be in English and both grammatically and syntactically sound.
Exceptions may be acceptable on a case-by-case basis.
11.1.18 In the Western culture, the assumed direction of instructions is from left to right and from top to bottom. These directions shall be used as much as possible. Considerable breach of this common rule shall make the artwork unsuitable.
11.1.19 All game instructions on the artwork shall be easily interpreted, clearly visible, not ambiguous, and sufficient to explain all game rules.
Common sense rules shall apply. Game play and device usage instructions shall be stated unambiguously and shall not be misleading to the player.
11.1.20 There shall be sufficient game instructions to allow a player to determine the correctness of prizes awarded. If random prizes are offered, the maximum value obtainable from the random prize shall be indicated. If the value of the random prize depends on credits wagered this shall be stated.
Government Notices 2024 11.1.21 All statements on the artwork shall be true. The pay scale on the artwork shall correspond to the pay scale used in the mathematical treatise as submitted to the TL.
11.1.22 The display of the result of a game outcome shall not be misleading or deceptive to the player (for example, it shall not improperly indicate a near miss). Where symbols appear on a pay line, these shall be clearly bisected by the pay line.
11.1.23 Initial player selection options shall be described (for example, selection of a runner in a horse race shall identify name, number and expected payout).
11.1.24 Player selection options once the game has begun shall be clearly shown on the screen.
11.1.25 The winning amount for each separate wager and total winning amount shall be displayed on the screen.
11.1.26 All artwork that is relevant to game play or displays information required by the player shall be clearly marked with a part number unique to that manufacturer and with the name or logo of the manufacturer. Successive versions of the artwork shall have different part numbers, if applicable.
11.1.27 All occurrences of the scattered symbols should be labelled with the word "scatters" (or an equivalent) where they appear on the artwork panel.
Government Notices 2024
11.1.28 Upon a win, all pay lines shall be clearly indicated. If it is possible to bet more than five lines, then upon a win for video machines, the pay lines shall be indicated in a manner such that all pay lines can be clearly identified by the player.
Game-specific artwork
11.2.1 Card games
In the case of card games, the following apply:
It shall be clearly stated if more than one deck of cards is used in the game.
The artwork shall clearly state if the rules of the game do not shuffle the deck after every game. In this instance, the artwork shall indicate when shuffles actually do occur.
As a minimum, the player shall be able to view a tabulated display of the paytable that shows all winning hands and their payouts when no game is in progress.
11.2.2 Blackjack In the case of blackjack, the following apply:
Insurance rules shall be clearly explained if insurance is available Pair-split rules shall be explained. Areas to be dealt with are the following:
 split aces have only one card dealt to each ace, if this is the game rule;
 further splits, if available; and  double-down after splits, if available.
Government Notices 2024 Double-down rules shall be clearly explained including limitations of which totals may allow a double down to be selected.
The current total of all hands, including the dealer’s total, shall be displayed during and at the end of the game. The term "Bust" or the equivalent may be used to indicate a hand whose total has exceeded 21.
Dealer play rules shall be clearly explained including special treatment of a soft 17 count, if any.
 Any limits on the number of cards that may be drawn by player or dealer (or both) shall be explained including winners declared (if any) when the limit is reached (for example, five under wins).
 Surrender rules shall be explained, if any exist.
 If the player loses on "dealer push" this shall be clearly explained.
 Deal rules used shall be clearly explained.
 Winning hands shall be clearly labelled as to the win category, for example, "blackjack", "six under" or
"push".
 If pair splits have occurred, the results for each hand shall be shown (total points, resultant win or loss category, amount won, amount wagered).
 Special rules, if any, shall be clearly explained.
 All player options that are available at any point in time shall be shown on the artwork.
11.2.3 Poker In the case of poker, the following apply:
 The artwork shall provide clear indication if stud poker rules apply. Draw poker is assumed if nothing is stated.
Government Notices 2024
The artwork shall provide a definition of winning combinations outside the scope of standard poker, for example, royal flush without wild cards, four of a kind, "jacks or better", and four deuces (when deuces are wild).
Wild card rules shall be clearly explained, for example, jokers wild or deuces wild.
Held and non-held cards, including recommended holds (if implemented) in draw poker or the equivalents shall be clearly marked on the screen, and the method for changing holds clearly displayed to the player.
 Winning hands shall be clearly labelled as to the win category, for example, "full house".
 All special rules outside the scope of common poker shall be clearly explained.
 When player options outside the scope of common poker are currently available, they shall be clearly explained on the artwork.
11.2.4 Simulated races This subclause refers to games with simulated races with for example, animals (for example, horses), vehicles (for example, motor bikes) and humans (for example, 100 m dash). The following apply.
 All participants in the race shall have characteristics that make it unique in appearance (for example, number, jockey colours).
The result of the race shall be clearly obvious and not open to misinterpretation.
If prizes are to be paid for combinations that involve runners other than just the first place finisher, the order
Government Notices 2024 of the place getters that can be involved with these prizes shall be clearly shown on the screen (for example, result 8-4-7).
Each meaningful result position shall be available for display in all last game replays.
The rules for alternative wagering options, for example, quinella, and the expected payouts shall be clearly explained on the artwork.
11.2.5 Scratch tickets This subclause refers to games that simulate a lottery scratch tickets or similar. The following apply.
a precise definition of which player options shall be taken to complete the game, shall be shown on the artwork;
 details of how payouts are won and their amounts shall be shown on the artwork, for example, three matching scratched symbols win that prize; and  all rules for symbols that may substitute in winning patterns shall be displayed on the artwork.
11.2.6 Roulette If standard roulette is simulated, the following rules apply (variations shall be considered on a case-by- case basis):
Each "zero" used shall be uniquely labelled (for example, "0", "00", "000").
 The simulated roulette wheel shall be in the identical format as a standard casino wheel (including colours of landing locations and positions of numbers) with the exception of the position of "zeroes" if more than one
Government Notices 2024 exist, in which case the "zeroes" may be placed arbitrarily.
A scorecard or description of all available wagers and their payouts shall be accessible by the player while not in game play.
The method of selecting individual wagers shall be explained by the artwork.
The wager(s) already selected by the player shall be displayed on the screen.
 The simulated ball spin shall result in a location that unambiguously determines the winning number.
11.2.7 Dice
This subclause refers to standard dice games. Variations shall be considered on a case-by-case basis. The following apply:
 Each face shall clearly show the number of spots.
 Simulated dice shall be of the same layout as standard dice (for example, the 1 and 6, 2 and 5, and 3 and 4, respectively shall be on opposite faces).
It shall be obvious, after each dice has been thrown, which side is face up.
The result of each dice shall be clearly visible or displayed.
There shall be a description of each wagering option available on the artwork. For example, the craps wagers
"field" and "hardway" shall be clearly explained.
 All possible wagering options available and obtainable at any point in time shall be displayed on the artwork.
Government Notices 2024
Awards layout
The awards for the winning combinations of each symbol shall be placed in an area that visually belongs to the symbol. This can be achieved with appropriate boxing. The symbol shall preferably be placed on the left-hand side of the award scale.
The number of symbols that is required to appear in the reels display window in order to trigger each award shall be indicated. These numbers shall line up with the awards in order to avoid any ambiguity as to which award corresponds to which number. The use of pointers is also encouraged.
If some symbols share the same pay scale, they shall be placed in an area that visually belongs to the pay scale. This may be achieved with appropriate framing or boxing. The group of symbols shall be associated with its award, and shall not invade the area that visually belongs to some other group of symbols if this could cause ambiguities.
 If the awards for multiple credits staked are tabulated, the number of credits bet required for each award shall be placed above (preferably) or underneath the awards' scale. Each such number shall have associated with it the word "credits" or an equivalent.
Common tabulations shall display the number of credits bet as column headings and the number of symbols required as row headings.
Government Notices 2024
Games that can be tokenized shall have all award references in credits and not in coins.
 The nature of all awards shall be clearly indicated. If some awards are in cash whilst others are in credits, this shall be stated.
 Positioning, size, colour and shape
 If game instructions refer to a particular symbol, preference shall be given to the use of the actual symbol rather than a description of the symbol.
For example, game instructions such as "when a pair of sunglasses occurs "shall become "when <sunglasses symbol> occurs ... ".
  Game instructions that belong to only one symbol or to a group of symbols shall be clearly associated with the symbol or group of symbols. This may be achieved with appropriate framing or boxing.
Additional wording such as "these symbols" may also be used.
 Symbols that are not characters or numbers shall maintain the same shape throughout all artwork.
  Game instructions shall be printed in a colour that contrasts with the background colour. For example, red print on a black background is hard to read for some people, and is not acceptable.
 Game instructions that refer to all symbols or
Government Notices 2024 awards shall read "all" (or an equivalent). If some symbols or awards are excluded from these instructions, this shall be indicated with wording such as "except" (or an equivalent).
Winning patterns
This subclause refers to spinning reel variations with draw poker characteristics where the player may hold one or more reels for a second chance to improve the hand. The artwork shall deal with the following:
held and non-held reels, including recommended reels, shall be clearly marked on the screen at all times;
the method for changing holds shall be clearly displayed to the player;
if the player is required to wager additional credits to participate in the hold reels phase of the game, this shall be stated; and  display that the player is able to hold or release reels.
All winning combinations relevant to the particular point in time of a game shall either be clearly displayed or shall be accessible. All non-defined combinations are assumed to be non-winning.
 The trigger combination(s) and all other conditions that have to occur in order to trigger a feature, shall be specified unambiguously. The action of the game when feature trigger patterns occur during the feature (for example, free games) shall be clearly stated
Government Notices 2024 on the artwork (for example, further triggers, bonus payout or no further trigger (or both)).
If generic winning patterns (graphical representation of how the symbols of the same kind shall appear) are only represented graphically (without the aid of a verbalized explanation), they shall be supplemented with numbers to indicate to how many correct symbols each pattern corresponds. An exception to this requirement is the case of unusual winning patterns (for example, X_X_x_X_X), where numbers shall not be displayed and the pattern shall be positioned in proximity to the prize.
Winning patterns that are not "left to right" or
"right to left" or "any", shall be clearly explained, preferably with pictorial representations.
 If it is possible to bet on multiple possible lines and it is not clearly obvious which reel positions are part of each of the possible lines, the additional lines shall be clearly displayed on the artwork, and appropriately labelled. The additional lines shall either be shown on static artwork or be available for display on a help or paytable screen or permanently displayed on all game play screens in a location separate from the actual reels.
This requirement applies to all standard five-reel games where lines greater than five shall be schematized on the artwork and appropriately labelled.
 This subclause refers to games, such as keno and bingo, where balls are drawn from a simulated cage
Government Notices 2024 or the equivalent and a player tries to pick in advance which of these balls are selected. The following apply:
the player shall be able to view or access a tabulated display of the scorecard that shows all winning payouts when no game is in progress;
any special rules that are outside the standard games of keno shall be clearly explained;
all of the player’s selections shall be clearly identified on the screen;
 the balls drawn shall be clearly identified on the screen;
 the game shall highlight balls drawn that match the player’s selections (i.e. "hits");
 special hits, if any, shall be clearly identified;
 the screen shall provide clear indication of how many balls were selected and how many hits occurred;
 rules for purchase of additional features of the game, if any, shall be explained;
 the artwork shall clearly state how the player makes or changes selections. The following areas to be dealt with:
 how individual numbers are picked;
 how individual numbers are cleared; and  how all selections are cleared.
The artwork shall explain all rules relative to free games. The following areas relative to free games shall be dealt with, in addition to the general requirements in 11.5.7:
Additional payouts for non-winners during the free game sequences, if any, shall be displayed on the artwork. A clear indication shall be given whether this payout is multiplied by credits staked per line or the total
Government Notices 2024 credits staked.
Any multipliers for prizes, special prizes, substitutes and other special rules during free games, shall be displayed on the artwork.
A clear display of an accumulated win amount is required during each stage of the free games if the LPM does not directly add wins to the credit meter.
If more than one free game is offered, the number of free games that has occurred or the number that remains (or the total number) shall be displayed.
 Appropriate game instructions shall define the number of possible lines and credits per line that are wagered during the free games.
The prizes for the winning patterns of each symbol shall be placed in an area that visually belongs to the symbol. This can be achieved with appropriate boxing or framing. The symbol or group of symbols shall be associated with its prize, and shall not invade the area that visually belongs to some other group of symbols if this could cause ambiguities.
The number of symbols required to appear in the reels display window, in order to trigger each prize, shall be indicated. These numbers shall line up with the prizes in order to avoid any ambiguity as to which prize corresponds to which number.
 Card faces shall clearly display the card value (for example, it shall be obvious which is a jack and which is a queen). Card faces shall clearly indicate the suite. The colour of the hearts and diamonds suites shall be red, clubs and spades shall be black. Jokers shall be
Government Notices 2024 easily distinguishable from all other cards.
This subclause refers to metamorphic games where the player still "pays" for the sequence game(s).
The following apply:
All instructions for the game including the differences between the main game and the metamorphic game shall be stated (for example, <character> appearing anywhere in window pays the original prize which started the feature).
There shall be a statement that the number of lines or number of credits wagered (or both) during the metamorphic sequence may not exceed the wager of the game or games that triggered the feature, if that is the rule of the feature.
Any special prizes, substitutes, multipliers or similar rules during the metamorphic sequence shall be clearly stated on the artwork.
 If the metamorphic sequence consist of more than one feature game, the number of games in the metamorphic sequence that have occurred or the number that remains (or the total number) shall be displayed.
This subclause refers to games where one or more bonus prizes may be paid to the player during the feature sequence. Generally, bonus prizes are awarded as a result of some second (or subsequent) screen animation. The following applies.
Criteria for entry to further bonus features as well as the initial entry shall be clearly stated.
All instructions and player choices for the bonus feature shall be clearly stated.
Government Notices 2024 A display of total amounts won shall be available at the end of each stage of the game including on second screen animations. This shall include display of bonus prizes won to date in multiple sequence bonus features.
If bonus prizes are multiplied, the artwork shall clearly state whether they are multiplied by credits staked per line or total where appropriate.
The artwork shall appropriately state that all wins occur on selected lit lines (and "except scatters", if applicable) or equivalent.
 The scattered symbol shall be clearly labelled with the word "scatters" on first occurrence in the game instructions. Further occurrences of the scattered symbol in the game instructions do not require further labelling.
The winning combinations and pays for scatters shall be explicitly stated or displayed.
 The following requirements apply for artwork for games where one or more reels are automatically
"held" for one or more "re-spins":
The rules for the criteria for the re-spin and which reel positions are held shall be clear and without possible misinterpretation. Examples of areas that shall be dealt with are:
 which reels shall be held, for example first two reels;
 whether held reels occur on winning or nonwinning patterns;
Government Notices 2024 the specific line where the trigger combination shall occur, if any (for example, "on the centre line"), or scattered if that is the actual requirement of the game; and if a partial number of reels (for example, 2, 3 or 4 reels) are held for some criteria, it shall be clearly stated what happens when the criteria form part of a larger pattern (for example, what happens when all five reels comply with said requirement).
If the trigger is a winning pattern and the pattern does not pay during re-spins, this shall be clearly stated on the artwork.
 The rules for extensions or termination of the respin sequences including additional held reels, for example, improvements to the original held combination(s), shall be clearly explained on the artwork.
In the case of games with rules that allow for the accumulation of tokens to qualify for a feature or multiple feature to be triggered or game metamorphosis, the artwork shall clearly show  the definition of the event that leads to the accumulation of tokens, a description of how many tokens are accumulated with each occurrence of the event,  a description of how many tokens are required to trigger the feature,  an indication of how many tokens are currently accumulated,
Government Notices 2024 if sub-tokens accumulate to tokens, a description of the number of sub-tokens needed to accumulate a token and the number of sub-tokens and tokens currently accumulated, if the accumulation of tokens may lead to free games, the number of possible lines and credits per line that shall be wagered during the free games, and game rules when further tokens are not accumulated during the feature sequence for events which normally would qualify to earn tokens.
Gamble feature
All gamble feature instructions should be easily interpreted, and they should suffice to explain all rules.
The gamble feature limit (if applicable) for a particular game and the maximum number of gamble features available should be clearly stated, preferably on the video display.
NOTE If wording exists that indicates the maximum award that can be won, it should be possible to win this award.
 When the gamble feature option is exited automatically before reaching the maximum number of gamble features available, the reason shall be clearly displayed.
 All references to gamble feature shall use words (for example, "gamble feature" or "double up") which cannot be misinterpreted to indicate some other feature.
 Any conditions in which the gamble feature option cannot be accessed should be specified.
If a gamble feature offers a choice of multipliers (for example, "pick a suit" which might have four
Government Notices 2024 outcomes), it shall be clear to the player what the range of choices or payouts are.
Once the player has selected a multiplier, it shall be clearly stated on the display which multiplier was selected.
Artwork wording 11.7.1 Conventions used in the wording of this subclause
The following conventions regarding artwork wording apply:
Some of the wording of this subclause is only relevant to reel games.
None of the wording used in the examples given is prescriptive. Because of the large variety of statements that can be constructed, only examples of a particular kind of statement are provided. For example, if one statement includes references to scatters, such as "except scatters", such references can be extended to a number of other statements. The reader is responsible for identifying such situations and constructing appropriate variations. Also, for some statements, opposite statements exist.
These opposites are not specified. For example, if the instructions say, "No free games can be triggered during free games", the opposite statement might read
"Additional free games can be triggered during free games", and vice versa.
Game instructions relative to triggers of feature games are also not specified, nor are other game instructions that do not vary between different games
Government Notices 2024 for the same manufacturer.
Not all the words used during features are included, since they might only be relevant for specific games.
Some of these statements are very general and shall be read in conjunction with some other, more specific statements in order to describe the rules of the game accurately.
Combinations of many of the statements are possible, but are not discussed.
 The symbol "x" or "X" is used to denote variables that can be symbols, numbers or letters.
All rules that relate to the game shall be able to be clearly displayed to the player.
 The artwork shall clearly state the rules for payments of prizes where multiple wins are possible.
The following shall be dealt with:
 A description of what patterns shall be paid when a pay line may be interpreted to have more than one individual winning pattern.
 Where the game supports multiple pay lines, a message that indicates wins on different pay lines are added or the equivalent shall be displayed.
 Where the game supports scatters, a message that indicates that scattered wins are added to pay line wins or equivalent, shall be displayed if this forms part of the rules of the game.
Treatment of coinciding scattered wins with respect to other possible scattered wins shall be clearly stated. For example, if both Pink Elephants and Red Frogs pay as scattered symbols and Purple Clovers substitute for
Government Notices 2024 both scattered symbols, the artwork shall state whether combinations of these scattered symbols pay all possible prizes or only the highest prize.
Where mixed symbol prizes are paid, the treatment of prizes that may be interpreted to be both mixed and straight winners shall be described.
In games that permit multiple credits to be wagered on selected lit lines, the artwork shall either clearly state that the win(s) for each selected lit line shall be multiplied by the number of credits wagered on that line or show a tabulation of all possible wagers and their payouts.
11.7.2 Examples of general statements in artwork
 "Win XXX credits on a lit or pay line" This indicates the maximum award that can be won for a single winning pattern. The total award awarded as a result of a play could exceed the XXX award, since a variety of awards can be won on different pay lines.
  "All wins to credit meter" All credits won are added to the credit meter.
  "Play 1 to XXX lines" or "Bet 1 to XXX credits per line" or "Play up to XXX credits" or "To start the game, press one of the XXX buttons" The button that starts a game (bet per line button or number of lines bet button) is specified, to avoid confusion. The maximum number of credits that can be bet is also displayed.
Government Notices 2024 If some of the instructions in 11.6.2 are obvious from the artwork displayed in the button panel or video screen, some of the wording can be omitted.
11.7.3 Examples of general mandatory statements
11.7.3.1
"Malfunction voids all pays and plays" Credits accumulated as a result of a failure of the LPM to function in the way in which it was designed and intended to function, are not valid and therefore shall not be paid.
11.7.3.2
"All wins shown in credits" The LPM only shows wins in credits.
11.7.4 Examples of coinciding wins statements
11.7.4.1
"Coinciding wins are added" Each symbol can be used only once for interpreting individual paying patterns. When two or more paying patterns are awarded, none of the symbols can participate in both winning combinations, except when the substitute symbol substitutes multiple times. If a winning combination consists entirely of substituting symbols, generally only the highest award is awarded, i.e. the award for the substituting symbols, or the award for the combination with the substituted symbols, whichever is the higher (except scatters). Other special cases that do not behave according to the above definition are clearly defined by additional wording.
11.7.4.2
"Coinciding wins on different lit or pay
Government Notices 2024 lines are added" Wins that occur on each chosen line are added to the wins meter.
11.7.4.3
"Highest win only on each/anyone lit or pay line" or "Highest win only" or "Highest pay line win only paid" or "Highest win only, except scatters" Only the highest award is awarded on each lit line. If scatters are added, an appropriate combination of game instructions shall be used.
11.7.5 Examples of statements regarding features
11.7.5.1
"Each of the non-winning lit lines during free games pays X credits multiplied by credits staked per line, including when scattered wins occur" Any non-winning chosen line pays X credits, including when a scattered win occurs on that chosen line.
11.7.5.2
"Non-winning combinations that occur on centre line during free games pay X credits multiplied by the number of credits staked, including when scattered wins occur" Any non-winning centre-line combination pays X credits, multiplied by credits staked, including the case when a scattered win occurs.
11.7.5.3
"During free spins, the initial win is not repeated" If the reels held during the free spins represent a winning combination and if such a combination is improved as a result of a free spin, the original
Government Notices 2024 combination is not paid again. Only if the initial combination is improved shall an award be paid.
11.7.5.4
"During free games all wins are doubled" Any win that occurs during the free games is at double the scheduled prize. If some prizes are offered only during free games, such prizes are also doubled when they occur. If prizes that are offered only during free games are already doubled, a statement excludes them from the above game instruction.
NOTE The word "doubled" can be substituted with any other multiplier.
11.7.5.5
"Free games cannot be won again during the feature" Free games can be triggered only during normal play. If a free game trigger occurs during the free game series, and a special prize is awarded in place of the series of free games, this is specified with an appropriate statement on the artwork.
NOTE This is only one of the many statements that regulate triggers of free games. Because these rules are game specific more cases are not discussed but should be treated on a case-by-case basis.
11.7.5.6
"During free spins, the initial win is repeated each time no bigger win occurs" If the reels held during the free spins represent a winning combination and if such a combination is not improved
Government Notices 2024 as a result of a free spin, the award of the win that started the feature is awarded again.
11.7.6 Examples of statements regarding scatters
"Scattered awards added to lit lines or centre line wins" or "Scattered wins are always added to pay line wins" or
"Coinciding scattered wins are added to pay line wins" Scattered awards are always added to wins that occur on the chosen lines even if they occur on the same line as some other win.
NOTE The statement "coinciding scattered wins added" is not acceptable.
11.7.7 Examples of statements regarding substitutes 11.7.7.1 The artwork shall state all rules relative to substitutes that participate in scattered wins. The following shall be dealt with:
if applicable, the artwork shall specifically state when the term "substitutes for all symbols" is used but the substitute does not participate in scattered wins (for example, <sub> substitutes for all symbols except scattered <scatter symbol>)
the artwork shall state payout rules for coinciding wins when there are multiple scattered win symbols and substitutes participate, including the situation where one or more scattered symbols may not appear; and the requirements in (a) and (b) also apply to any change of substitutes, if this occurs.
Government Notices 2024 11.7.7.2 If there is a feature where a symbol may substitute in a winning pattern when the symbol is not on a pay line, this shall be clearly specified on the artwork.
11.7.7.3 The artwork shall clearly state if the game provides for a change of substitutes, (for example, during free games) and any special conditions that might apply.
11.7.7.4 If the game provides for extra pays or if multipliers apply when substitutes participate in winning patterns, a clear explanation shall be provided.
11.7.7.5 If the game provides for multipliers to apply when substitutes participate in winning patterns, the multiplication factor or a tabulation of all prizes with possible multipliers shall be displayed.
11.7.7.6 If extra pays or multipliers apply when substitutes participate in winning patterns, the handling of winning patterns where multiple substitutes participate shall be clearly explained.
11.7.7.7 A substitute symbol acts like a wild card in a card game.
11.7.7.8
"X substitutes for A, B, C ..." Only the symbols indicated are substituted. If more than one substitute symbol exists, the range of symbols that are substituted by each substitute is specified.
11.7.7.9
"Each symbol can participate only once
Government Notices 2024 in any pay line win" When substitute symbols are used, to clarify the fact that the substitute symbol pays only in the highest paying pattern, wording to this effect shall be used. Also to avoid confusion when any paying pattern is used, such wording is desirable.
11.7.7.10
"X substitutes for all symbols and for all scattered pays at the same time" If a game offers two or more scattered symbols which are substituted by the symbol X, this wording explains that X substitutes up to a number of times: once in a pay line winning pattern, and once for each scattered symbol. Scattered symbols are substituted even when none of the scattered symbols appear on the display.
11.7.7.11
"If one or more X substitute in a winning pattern the prize for that winning pattern is doubled.
Doubled prizes are shown in the coloured column." The substitute symbol X doubles the prize of a winning pattern in which it substitutes. Prizes for winning patterns for the symbol X are not doubled as the symbol X does not substitute for itself. If the symbol X also doubles the prizes for scatters, this is indicated on the artwork with appropriate additional wording.
11.7.7.12
"X substitutes for all symbols, including scatters" The symbol X substitutes a number of times concurrently: once for any non-scattered symbol and once for a scattered symbol. If X can substitute in two different winning combinations of non-scattered
Government Notices 2024 symbols, it substitutes only in the highest paying one.
If X substitutes several times on each line, including for non-scattered symbols, this is stated on the artwork. The symbol X always substitutes for scatters even if no scattered symbols are displayed. If X is substituting, it does not pay for its own winning combinations, except when it is substituting for scatters.
11.7.7.13
"X Substitutes for all symbols
[Optional: Including or Except Scatters]" The symbol X may substitute in any winning pattern in replacement for a symbol required by that pattern (for example, queen/substitute/queen, the substitute qualifies as a queen to make three queens). Unless the optional
"except scatters", or the equivalent, is used, the substitute participates in scattered wins. Further qualification may be required to clarify circumstances of games with coinciding wins rules.
11.7.7.14
"X substitutes for all symbols except A, B, C .." The symbol X substitutes for every symbol except the symbols as indicated. If more than one substitute symbol exists, the range of symbols that are excluded by each substitute is specified.
11.7.7.15
"Every X that substitutes in a win combination multiplies the award for that combination by XX" The award of the combinations is multiplied by XX for each substituting symbol.
Government Notices 2024 11.7.7.16
"If one or more X substitute in a win combination, the award for that combination is doubled.
Doubled awards are shown in the coloured column" The substitute symbol X doubles the award of a combination in which it substitutes. Awards for winning combinations for the symbol X are not doubled because the symbol X does not substitute for itself. If the symbol X also doubles the awards for scatters, this is indicated on the artwork.
11.7.7.17
"X substitutes for all symbols, including centre line and both scattered pays all at the same time" or "X substitutes for all symbols and both centre line and scattered pays at the same time" If a game offers two scattered symbols that are substituted by the symbol X, this wording explains that X substitutes up to three times: once in a centre-line combination, and once for each scattered symbol. Scattered symbols are substituted even when none of the scattered symbols appear on the display.
11.7.7.18
"X substitutes for all symbols and X can be shared multiple times when substituting" The symbol X can be used as a substitute as many times as required to complete winning combinations if at least one symbol of the winning combination is displayed. If no symbols of a winning combination other than X are displayed, then X does not substitute, but it pays for its own winning combination. If X is substituting, it does not pay for its own winning combinations, except when it is substituting for scatters. X always substitutes for scatters.
Government Notices 2024 11.7.7.19
"Every X that substitutes in a winning pattern multiplies the prize for that winning pattern by XX." The prize of the winning pattern is multiplied by XX for each substituting symbol.
11.7.8 Examples of statements regarding tabulation
"The award for one credit staked is multiplied by the number of credits staked (per line)" If the pay scale for one credit is tabulated only for a few possible number of credits staked, the partial tabulation acts as the sample or guideline. To obtain an award that is not covered in the tabulation, the award for one credit staked is multiplied by the number of credits staked.
Wording such as "Wins multiplied by credits staked" is not appropriate if partial tabulation exists because it does not state which awards are multiplied.
If partial tabulation exists, the artwork shall clearly indicate that the prize for one credit (or other appropriate bet) staked is multiplied by the number of credits bet (per line). Alternate game instructions shall ensure that it is not possible to incorrectly assume that the tabulated prizes are further multiplied by credits bet.

"Credits Bet" or "Total Credits Bet" Used on multi-line games to distinguish between total credits wagered on a game and credits bet per line.

"Credits bet per line" If wins for different credits bet per line are tabulated, use of this wording as a heading of a column in the tabulation
Government Notices 2024 indicates that the awards are for credits bet per line.

"All wins multiplied by credits staked" or "All wins multiplied by credits staked per line" This wording shall only be used if the pay scale for one credit bet is displayed and the full tabulation of the award scales for additional credits bet is not displayed.
If a full award scale tabulation for any number of credits bet is already displayed, the wording shall also say "As indicated".

"These wins multiplied by credits staked (per line)" or "Scattered pays are multiplied by the total number of credits staked" The wins that visually belong to the above statement are multiplied by the number of credits staked. If some wins are excluded from the above statement, these game instructions shall be appropriately modified.

"Credits" If wins are multiplied by the total number of credits staked, the heading of the columns of the tabulation indicate the number of credits required for each award.
11.7.9 Examples of statements regarding winning lines 11.7.9.1 "All wins on lit/bet lines only" (viewed in conjunction with a scatters statement)
All wins (except scatters) are paid only when the combination appears on a selected lit line.
11.7.9.2 "All wins on centre line, except scatters" or
Government Notices 2024
"Centre line pays only" (viewed in conjunction with a scatters statement) or "All wins on centre line only" (viewed in conjunction with a scatters statement).
Scattered wins can appear on any line according to the specified winning pattern. Other combinations are only paid on the centre line.
11.7.10 Examples of statements regarding winning patterns 11.7.10.1
"Of a kind" When many symbols share the same award scale, the wording "Of a kind" shall be positioned immediately above, beneath or beside the number of symbols required to complete a winning combination. The wording "Of a kind" is preferable to "Of a kind pays", to avoid a possible misinterpretation of an award with the numbers that indicate the winning pattern.
11.7.10.2
"All pays left to right only, including scatters" For example, for a five-reel machine, all awards are awarded for combinations of one, two, three or four of a kind from left to right, or for five of a kind.
11.7.10.3
"All pays left to right or right to left (or both), including scatters" Awards may be awarded for combinations of one, two, three or four of a kind in a sequence from either side, or for five of a kind.
11.7.10.4
"All pays left to right, except scatters" The winning patterns for scatters are specified
Government Notices 2024 separately.
11.7.10.5
"All pays left to right and right to left, except scatters" The winning patterns for scatters are specified separately.
11.7.10.6
"Mixed:<symbol X> or <symbol Y> or <symbol Z> mixed"
Any combination of the symbols X, Y, Z that appear on the pay line (or scattered if the symbols are scatters)
and according to the specified paying pattern shall win the indicated award.
NOTE This is defined as occurring when two or more winning patterns of a distinct kind are displayed.
If prizes can be awarded for mixed or grouped symbols, the artwork shall clearly specify the grouping of the symbols either by placing the symbols in an area that clearly belongs to the pay scale and labelled with the term "mixed" (or the equivalent) or by using a descriptive term that clearly defines the grouping.
11.7.10.7
"All pays for two or more adjacent symbols, except scatters" The winning patterns for scatters are specified separately.
11.7.10.8
"All pays for two or more adjacent symbols, including scatters"
Government Notices 2024 Awards may be awarded for combinations of two, three or four of a kind beside each other on a line, or for five of a kind on a line.
Significant events requirements
General 12.1.1 The LPM shall be programmed to create the event response internally and, where required, deactivate game play.
12.1.2 In the following list, four types of significant event are defined:
a)
type 1: information only (no deactivation);
b)
type 2: events that lead to automatic deactivation but also allow for immediate automatic reactivation when the problem is solved (for example, authorized door open);
c)
type 3: events that lead to automatic deactivation and require manual reactivation; and d)
type 4: events that lead to automatic deactivation and require manual reactivation, but only after the GRA audit procedures have been followed.
These procedures might involve immediate approval for reactivation, or the approval could be withheld until physical inspection by an GRA inspector is completed.
12.1.3 By definition, all type 4 events shall be logged.
Government Notices 2024 NOTE The phrase "manual reactivation" is understood to include closing of the logic door (if necessary) or turning of a reset key.
12.1.4 Significant events other than type 1 that occur on a LPM shall cause a clearly displayed message that an event has occurred and, unless otherwise indicated, shall also result in the following:
all player inputs shall be disabled, including coin and banknote input;
an identifiable alarm shall be activated, which may be either a tower light, or a sound of at least 1,5 s duration (or both);
any game result shall be saved; the reels or video display shall not display a false game outcome; and  if the LPM was in CDD payout, the CDD shall be turned off and the brake applied.
12.1.5 The following actions shall be performed, if possible, on clearing of the fault on an LPM:
any messages shall be removed;
any relevant player inputs shall be re-enabled;
the alarm shall be turned off; and  any game play when the fault event occurred shall restart from the beginning of the play or from the point at which the interruption occurred and conclude normally, using the data that were saved previously.
12.1.6 All LPM fault conditions shall activate an alarm, which shall include either a tower light or sound (or both).
Government Notices 2024 12.1.7 To assist with service and fault diagnosis, the nature of the event shall be displayed.
LPM and terminal events
Configuration change (type 4)
Change of denomination, switches or jumpers, etc.
NOTE 1 It is acceptable if the LPM only detects the changes when restarting.
NOTE 2 Reportable changes include any change to any configuration that alters the metering or the game outcome or the RTP of the game. Changes that need not be reported include, for example, the sound, the tower light, settings that might enable or disable a peripheral, or changes to the visual aesthetics of the LPM.
Master reset (type 4)
Intentional memory clear of the RAM and other volatile memory of a LPM has occurred.
Error detected in volatile memory (type 4)
Failure of internal test.
The failure of some test(s) means that the LPM cannot function correctly, in which case it shall disable itself immediately.
 Logic area access (type 4)
Opening of the logic area door.
The LPM shall detect the opening of the logic area door (or access to the logic area).
Government Notices 2024
Power on (type 1)
Power is successfully restored and the device can operate.
 Logic area closed (type 1)
A sensor registers that a logic door has been closed.
 Enter test or audit mode (type 2)
If the LPM has a test mode or special staff or audit mode, a significant event shall be signaled when such mode is entered.
 Exit test or audit mode (type 2)
If the LPM has a test mode or special staff or audit mode, a significant event shall be signaled when such mode is exited.

"Coin in tilt" or "Coin out tilt" (type 2)
Sensors in the coin path shall indicate when a coin is jamming the path.
 CDD empty or malfunction (type 2)
"CDD runaway", "coin out tilt" or "extra coin(s)
paid" (type 2)
One or more coins are improperly paid by the CDD.
General enclosure access (type 2)
Opening of outer enclosure door, excluding the drop box door.
Government Notices 2024 Drop box door open (type 1)
Opening of drop box door.
 Enclosure door closed (type 2)
A sensor registers that a door has been closed.
 Cancel credit (type 2)
Any incident of a manual cancel credit (for example, due to book or hand pay) shall indicate a significant event.
The value of the credits shall be included in the significant event report.
 Low memory back-up battery (type 4)
The voltage that is produced by the battery or another device for maintaining the contents of RAM is approaching a level below which the memory cannot be maintained for a minimum of 14 d without mains power and data might be lost or corrupted.
 Coin interference (type 2/R)
External interference with a coin or token acceptor or validator. This refers to coin yo-yo, stringing, etc.
 Reel error (type 2)
A reel position does not agree with software control.
 Collect credit (type 1)
Cashout that exceeds the limit specified by legislation.
NOTE This significant event is not specified in Mauritian legislation at present, but may be required later.
Government Notices 2024 Banknote receptacle is removed (if the banknote storage area uses a receptacle) (type 2)
The LPM shall automatically disable itself.
Banknote storage area access (type 2)
When the banknote storage area is accessed.
NOTE This event is intended for use only with LPMs where the banknote storage area is external.
Banknote acceptor mechanism is disconnected (type 1).
 Software validation or signature failure (type 3)
It is assumed that modification or unauthorized reading (or both) of the contents of the restricted components of the LPM or loading of unapproved software (or both) could have occurred.
The LPM shall be manually reactivated after the problem is rectified.
 Game play deactivated (type 4)
Deactivation of game play.
 Game play activated (type 1) (Activation includes reactivation of game play).
Activation and deactivation at normal commencement and conclusion of business require the generation of significant events.
 Enter Demonstration Mode (type 2/R).
Where demonstration mode is permitted by legislation
Government Notices 2024 and the LPM enters this mode, it shall create and transmit a type 2/R event.
Exit Demonstration Mode (type 2/R)
Where demonstration mode is permitted by legislation and the LPM exits this mode, it shall create and transmit a type 2/R event.
 Credit limit exceeded (type 1/R)
Machine credit that exceeds the limit specified in legislation.
Only the first occurrence during a particular customer’s session shall be sent.
 Maximum prize win (type 1/R)
Winning of a prize that equals the limit specified by legislation.
 Printer failure (type 2)
The software shall register and react to any printer fault conditions, and shall allow the machine to complete the printing of the current ticket, if possible, and then pause printing and display an appropriate on-screen message until the problem has been solved and rectified.
 Player and staff cards (if applicable)
 Unauthorized card (type 1/R)
Use of a stolen or unauthorized staff machine card or player card.
The LPM card reader shall not accept an illicit card or a card that is not authorized for use at that specific time.
Government Notices 2024
Unauthorized staff PIN (type 1/R)
Incorrect PIN entered three times consecutively with a staff machine card. The system shall ensure that the card is blocked from any further use.
NOTE It is not necessary to disable the LPM or the player interface.
Unauthorized player PIN (type 1)
Incorrect PIN entered three times consecutively with a player card.
The system shall ensure that the card is blocked from any further use.
NOTE It is not necessary to disable the LPM or the player interface.
 Banknote acceptance (if applicable)
Banknote reject state (type 1)
Connection with the Central Electronic Control System for Gaming Machines (CEMS-GM)
Interfacing Component 13.1.1. Each LPM shall equipped with an interfacing Component which may include a G2S Converter Board and/or Software. The Converter Board must be located either inside the logic area or outside the logic area in a separately installed converter board housing with separately lockable door.
Government Notices 2024 13.1.2. The converter board will cater for following scenarios:
1. G2S LPMs 2. Multiple Legacy Gaming protocols including SAS.
Network and communication The IPv4 Network addressing scheme is assumed as a basis for the bi-directional communication between the CEMS-machine and the gaming machines.
Communication between the LPM and the CEMS-
machine shall be end to end encrypted with a level no less than 256 bit AES or other comparable method. The encryption mechanism may use a fixed or a dynamic key.
The LPM or its built-in converter board shall use the IGSA G2S protocol for the communication with the CEMS-machine. All the G2S Classes needed to cover the requirements laid down in this regulation must be fully supported.
The LPM Operator is responsible to ensure that its LPM or its built-in converter board is sending gaming data to the CEMS-machine using G2S Protocol.
Data transfer The LPM or its built-in converter board shall have the capability of automatically and continuously transferring all mandatory data to the CEMS-machine:
auditing meters, transactions, significant events,  progressive jackpot information including Hit, display value per jackpot instance, jackpot meters per participating LPM,
Government Notices 2024 control information about the gaming machines and its built-in converter board (authentication as required by regulatory bodies). Each LPM must be identifiable through unique serial number and identification number that uniquely identifies the LPM to the CEMS-machine player tracking information (such as identity of the player, time and money spent at an LPM), and system security and management data, including time synchronization data are communicated from the LPM to the CEMS-machine and is available for the specified accounting and reporting periods.
NOTE Data transfer to be transferred can be subject of modification if required by the MRA and the technical specifications of the CEMS-machine
Government Notices 2024
