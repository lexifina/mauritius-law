# SECOND SCHEDULE

[Regulations 4, and 9(1)]
Technical Standards for Server (Ref: GRA/TS-LMCS/2024)
Introduction These technical standards are supplementary to and are not intended to derogate from any provisions in the Gambling Regulatory Authority Act (Act 9 of 2007 – 10 September 2007) and its subsidiary legislations. In the event of any inconsistency, the provisions in Gambling Regulatory Authority Act (Act 9 of 2007 – 10 September 2007) and its subsidiary legislations shall apply The intention of GRA/TS-LMCS/2024 is to place sufficient controls on software and operations on the server referred to under Section 28(5) of the Gambling Regulatory Act to ensure that wagering is fair, safe, secure, reliable and auditable.
It is not the intention of GRA/TS-LMCS/2024 to unreasonably
a)
mandate a single solution or method of realizing an objective, b)
limit technology application of software, c)
limit creativity and variety of choice, d)
limit marketability, or
Government Notices 2024 e)
advantage any supplier or manufacturer of software.
Alternative implementations to the requirements contained in GRA/TS-LMCS/2024 will be considered on a case-by-case basis by the GRA.
Situations or considerations that arise from evaluation of systems, which have not been addressed in this document (for example, owing to omissions or the use of new technology), will be resolved at the discretion of the GRA.
Government Notices 2024 
CONTENTS SCOPE ................................................................ 127 GENERAL NOTES ........................................... 127 DEFINITIONS AND ABBREVIATIONS ....... 127 3.1 DEFINITIONS.................................................. 128 3.2 ABBREVIATIONS ............................................ 135 GENERAL REQUIREMENTS ........................ 136 4.1 DOCUMENTATION ......................................... 136 4.2 DATA INTEGRITY ........................................... 138 ELECTRICAL REQUIREMENTS ................. 139 5.1 GENERAL REQUIREMENTS ............................. 139 5.2 ELECTRO-MAGNETIC COMPATIBILITY (EMC) 139 5.3 ELECTRO-MAGNETIC INTERFERENCE ............. 140 5.4 ELECTRO-STATIC INTERFERENCE .................. 140 COMPUTER AND PERIPHERAL HARDWARE REQUIREMENTS .......................... 140 6.1 CRITICAL MEMORY REQUIREMENTS .............. 140 6.2 PROGRAMMABLE LOGICAL ELEMENTS (IF APPLICABLE) ............................................................ 141 6.3 PROGRAM MEMORY STORAGE REQUIREMENT (IF APPLICABLE) ............................................................ 141 6.4 CIRCUIT BOARDS (IF APPLICABLE) ................. 141 6.5 COMMUNICATION .......................................... 141 6.6 VIDEO MONITORS AND TOUCH SCREENS (IF APPLICABLE) ............................................................ 142
Government Notices 2024 6.7 PRINTERS (IF APPLICABLE) ............................ 142 SOFTWARE REQUIREMENTS .................... 142 7.1 GENERAL ...................................................... 142 7.2 VERIFICATION OF SOURCE CODE COMPILATION ...
...................................................................... 143 7.3 VALIDITY CHECKS ......................................... 144 7.4 CRITICAL MEMORY STORAGE ........................ 144 7.5 PROGRAM MEMORY STORAGE ....................... 145 LMCS FUNCTIONAL REQUIREMENTS .... 148
8.1 AUDITING INFORMATION ............................... 148 8.2 CASH-OUT BY PRINTED TICKET ...................... 148 8.3 CLOCKS ......................................................... 148 8.4 ELECTRONIC FUNDS TRANSACTIONS .............. 150 8.5 CENTRAL LOGGING OF INFORMATION ............ 151 8.6 CONTROL OF GAMBLING EQUIPMENT ............. 152 8.7 BACKUPS AND RECOVERY ............................. 153 8.8 ENCRYPTION OF STORED DATA ...................... 154 8.9 RECORDING OF GAME PLAY STATISTICS ........ 155 8.10 RECORDING OF SIGNIFICANT EVENTS ............ 155 8.11 SECURITY OF THE SIGNIFICANT EVENT LOG ... 156 8.12 STORAGE OF THE SIGNIFICANT EVENT LOG .... 156 8.13 SYSTEM SECURITY REQUIREMENTS ............... 156 8.14 PERMITTED DEVICES ..................................... 157 8.15 TRANSACTION RECORDING ............................ 157 COMMUNICATION REQUIREMENTS ...... 157 10 DATA COMMUNICATION REQUIREMENTS
............................................................................. 158 10.1 REMOTE CONTROL OF MACHINES ...... 158
Government Notices 2024 10.2 COMMUNICATIONS FAILURE AND RECOVERY 159 10.3 ACCURACY OF COMMUNICATIONS SPEED ...... 159 10.4 ERROR DETECTION ........................................ 160 10.5 ERROR DETECTION AND RECOVERY ............... 161 10.6 MESSAGE RECOVERY .................................... 161 10.7 FLOW CONTROL ............................................. 162 10.8 HIGHER LEVEL PROTOCOL ............................. 162 10.9 LAYERED PROTOCOL ..................................... 162 10.10 MESSAGE AUTHENTICATION IN LOW LEVEL COMMUNICATION ..................................................... 163 10.11 MESSAGE FRAMING IN LOW LEVEL COMMUNICATION ..................................................... 163 10.12 MULTI-DROPPING ...................................... 164 10.13 PERIOD METERS ......................................... 165 10.14 SOFTWARE METERS ................................... 165 10.15 RESTART OR RECOVERY OF COMMUNICATION .
.................................................................. 165 10.16 SIMULATOR ............................................... 166 10.17 DATA STORAGE, DATA PROTECTION AND DATA INTEGRITY ...................................................... 166
SIGNIFICANT EVENT REQUIREMENTS .. 167 11.1 GENERAL ................................................... 167 11.2 MACHINE/TERMINAL EVENTS ......................... 168 11.3 PLAYER/STAFF CARDS ................................... 175 11.4 BANKNOTE ACCEPTANCE .............................. 176 11.5 LARGE WIN EVENTS ....................................... 176 
Government Notices 2024 1 Scope
GRA/TS-LMCS/2024 specifies the general hardware and software requirements and the list of significant events required by the Mauritius Gambling regulatory authority (GRA) for a local monitoring and control system.
2 General notes
NOTE 1 There might be additional requirements for components of the LMCS that are built into another device. For example, there are requirements for electromagnetic interference (EMI) in GRA/TS-GM/2024 that affect interface cards or player tracking units in a gaming machine (GM), amongst other criteria.
NOTE 2 If the LMCS has jackpot controller functionality it shall meet the applicable jackpot controller requirements found in GRA/TS-GM/2024
NOTE 3 for the purpose of this standard, “machine” refers to gaming machines, limited payout machines or any machine used for gambling activities that is required by legislation to be connected to a local monitoring and control system
3 Definitions and abbreviations For the purposes of this document, the following definitions and abbreviations apply.
Government Notices 2024 3.1 Definitions
3.1.1.
banknote acceptor bill acceptor bill validator note acceptor device that is fitted with photo-optic and other sensors (internal or external to the device) and that is used to accept and validate paper or plastic legal tender or coupons.
NOTE Where reference is made to a "Bill acceptor system", this is intended to include all bill handling components, whereas "Bill validator system" refers to the validator unit and its sub-components, excluding other parts of the handling system.
3.1.2.
bet means:
a) stake, or stake on behalf of another person; or b) expressly or impliedly, undertake, promise or agree to stake on behalf of another person, any money or money's worth on any event or contingency.
3.1.3.
cash a) means money, in notes or coins, of Mauritius or in any other currency; and b) includes any cheque which is neither crossed nor made payable to order, whether in Mauritius currency or in any other currency;
Government Notices 2024 3.1.4.
critical data data contained in critical memory as follows:
all audit metering required;
machine or game configuration data (or both);
information that pertains to the last five games (including the current game, if incomplete);
 software state (the last normal state the machine software was in before interruption);
 current credits; and  information regarding any significant events.
3.1.5.
critical memory memory locations for storing critical data
3.1.6.
electronic funds transfer advanced funds transfer system whereby credits are transferred to or from a by any means other than coins, tokens or banknotes
3.1.7.
equipment any hardware, software, firmware, flashware or any combination in whole or in part of these intended for use in gambling.
3.1.8.
error event set of operational conditions for a machine that constitutes a deviation from the normal behaviour or the parameters
Government Notices 2024 specified during a game, during idle mode or during data interchange with another machine
3.1.9.
game combination of events, including player interaction with the machine, that determine what prize may eventually be won from an amount staked or bet by the player
NOTE 1 Definitions of "game" in legislation take precedence over this definition.
NOTE 2 The game commences when the player makes a bet from the player's credit meter that is not part of any previous game, or inserts one or more coins or any form of wager and game play is initiated.
NOTE 3 The game is considered completed when the player cannot continue play activity without committing additional credits from the credit meter or CAD, and has no credits at risk.
NOTE 4 The following elements are all considered to form part of a single game, in other words, the game is not considered to have been completed until no more elements are available for play:
games that trigger a free game feature and any subsequent free games;
features occurring or triggered in a single game;
"second screen" bonus feature(s);
 games with player choice (for example, draw poker or blackjack);
Government Notices 2024
games where the rules permit wagering of additional credits, for example, blackjack insurance or the second part of a two-part keno game; and
gamble feature (for example, double-up).
NOTE 5 The game is not considered to be completed until all the appropriate meters for the game have been updated.
3.1.10 gaming machine a) means an electro-mechanical or other device which, on insertion of a coin, bank note, electronic credit, token or similar object or on payment of any other consideration, is available to be played or operated and the playing or operation of which, by reason of the skill of the player or operator or through an element of chance or both, may deliver, or entitle the person playing or operating the machine, or any other person, to receive cash, cheques, credit, electronic credits, debits, tokens, tickets or prizes; and b) includes a machine:
i. which produces a random combination of symbols on reels; or ii. on which a player is able to play roulette, bingo, 21, blackjack, chemin de fer, baccarat, poker, Chinese roulette, keno or on horse racing or games of similar type, iii. but does not include an amusement machine or limited payout machine;
Government Notices 2024 3.1.11 Inspector means a person employed as such by the Authority under section 14 (1) of the Gambling Regulatory Authority Act; and includes i.
any person authorised in writing by the Chief Executive under section 14(2) of the Gambling Regulatory Authority Act; and ii. the Director-General or any officer under the Mauritius Revenue Authority Act, authorised in writing by the Director-General to act as inspector
3.1.12 jackpot award, in excess of the maximum prize as specified on a game's paytable, that is available to be won by a player as a result of activity on a machine
3.1.13 legislation national legislation that deals with gambling, wagering, betting or horse-racing and any regulation or rule made in terms of such Act
3.1.14 limited payout machine means:
a)
an electromechanical machine;
b)
a virtual, multiplayer station or stand-alone roulette machine;
c)
or any other device,
Government Notices 2024 which complies with such technical standards as the Board may approve and which, on insertion of a coin, bank note, player card, electronic credit, token, or similar object or on payment of any other consideration, enables a person to play a game approved by the Authority, whereby the person, by reason of skill, or through an element of chance or both, receives electronic credits, tokens, jackpots or tickets that are exchangeable in return for prizes and that are limited to:
i. one opportunity or more to play a further game;
ii.electronic credits, tokens, jackpots or tickets for one or more cash prizes with a combined retail monetary value not exceeding MUR 10,000 or such other amount as may be prescribed; or iii.cash equivalent to the amount that the person inserts in the machine; “limited payout machine operator” means a person licensed to operate a limited payout machine;
3.1.15 local server computer(s) of a local monitoring and control system on which the software is loaded.
NOTE The primary databases in which gambling information and critical data are stored are considered to form part of the system.
3.1.16 master reset intentional memory clear of the random access memory
(RAM) and other volatile memory of a machine RAM
Government Notices 2024
3.1.17 memory locations within the machine for storing electronic data, and the data stored therein
3.1.18 Local Monitoring and Control System local server, data controller unit, bank controller and communications interface to each gaming machine and the connections between them located at such place designated by the operator.
3.1.19 period meter soft meter meter implemented in software that is used in a similar way to the odometer (for example, "trip meter") on a car
NOTE This meter is used to record meter values since a given event (for example, coins and bills in since the last clearance).
3.1.20 progressive jackpot additional variable award (additional to the game's paytable) available to be won by a player as a result of an event on a machine
NOTE The progressive jackpot starts at the base value and is incremented by a nominated amount based on
Government Notices 2024 activity on the machine(s) connected to the progressive jackpot equipment.
3.1.21 significant event set of operational conditions to be recorded by the local monitoring and control system for machine(s) during a game, during idle mode or during data interchange with another machine
3.1.22 site data logger on-site or intermediate data collector for a local monitoring and control system
NOTE Includes data collection units contained within, or as part of, machine(s).
3.1.23 test laboratory TL laboratory whose test results are accepted by the GRA
3.2 Abbreviations ARQ automatic retry query GRA Mauritius Gambling Regulatory Authority CAD coin acceptance device CDD coin dispensing device CPU Central processing unit CRC cyclic redundancy check EMC electromagnetic compatibility
Government Notices 2024 EPROM erasable programmable read-only memory ESD Electro-Static Discharge I/O input/output LAN local area network MAC message authentication code MUT Mauritius time LMCS local monitoring and control system NAK negative acknowledgement NTP Network Time Protocol PCB printed circuit board PIN personal identification number PLD programmable logic device PSTN public switched telephone network RAM random access memory RFI Radio Frequency Interference RNG random number generator ROM read-only memory RTP return to player SNTP Simple network time protocol TL test laboratory WORM write-once read-many
General requirements
4.1 Documentation
4.1.1. Each LMCS shall have readily available and pertinent operating and service manuals.
Government Notices 2024
4.1.2. The operating manual shall accurately depict the use of the LMCS in its operating environment and shall provide sufficient detail and be sufficiently clear in its wording and diagrams to enable the relevant personnel to understand the manual with minimal guidance.
4.1.3. The service manual shall accurately depict the LMCS that it is intended to cover and shall provide sufficient detail and be sufficiently clear in its wording and diagrams to enable a competent person to perform repair and maintenance in a way that is conducive to the long-term reliability of the LMCS.
4.1.4. Documentation of the protocol shall clearly explain all messages, conventions, definitions, data formats, etc, used in that protocol.
4.1.5. The protocol documentation shall clearly state the data formats that shall be used for all data components used.
Examples of areas that shall be specified are:
a) byte order for data that contain more than one byte.
This shall be specified as either Big Endian / Motorola / Left to Right or Little Endian / Intel / Right to Left;
b) bit order where bits are referenced. There shall be an indication whether bit numbering starts from 0 or 1 and whether it runs from left to right or right to left;
c) negative number format, where used, shall be specified (for example, ones complement, twos complement);
d) string definition shall be specified including
Government Notices 2024 1) string termination indication (for example, ending null or preceding length byte), 2) string maximum lengths, and 3) padding techniques, if any, for strings less than the maximum length; and e) special characters, including escape sequences. If used, each character or sequence shall be clearly identified as to its function for example, formatting or font sequences).
4.1.6. Software documentation shall include an edit history that provides details of all changes to code (what, why, who and when).
4.2 Data integrity 4.2.1. Any data prescribed to be transmitted to an LMCS by an associated machine shall be recorded in the database of the LMCS in a manner that accurately represents the data sent from the machine. It should not be possible to erase or alter any data in part or in whole without an error event being created and reported, and all available details of the erasure or alteration logged in an error log for manual intervention.
4.2.2. The minimum purpose of the LMCS is to automatically and continually gather, receive and record in an electronic format, all the required meter data and significant events data from all machine(s) attached to the LMCS. These meters and events are to be as specified in this document and as may be required by the GRA.
Government Notices 2024 4.2.3. The data in the LMCS shall be recorded as was entered into the database
Electrical requirements
5.1 General requirements
5.1.1. All connectors and wires shall be easily identifiable (including representations in the manuals).
5.2 Electro-Magnetic Compatibility (EMC)
5.2.1. Electrical and mechanical parts and design principals of the LMCS equipment shall not subject a player to any physical hazards. The independent test laboratory does not make any finding with regard to Electro-Magnetic Compatibility (EMC), as that is the responsibility of the manufacturer of the LMCS equipment, or those that purchase it. Such EMC testing may be required under separate statute, regulation, law, or act and should be researched accordingly by those parties who manufacture or purchase said LMCS equipment. The independent test laboratory does not test for, is not liable for, nor makes any findings related to these matters. However, during the course of testing, the independent test laboratory shall inspect for marks, symbols or compliance reports indicating that a gaming device has undergone product safety or other similar compliance testing by some other party.
Government Notices 2024 5.3 Electro-magnetic interference
5.3.1. LMCS equipment shall not create electronic noise that affects the integrity or fairness of the neighboring associated equipment
5.4 Electro-static interference
5.4.1. Protection against ESD requires that the LMCS hardware be earthed in such a way that static discharge energy shall not permanently damage or permanently impact the normal operation of the electronics or other components within the LMCS. The LMCS may exhibit temporary disruption when subjected to a significant external ESD with a severity level of 27kV air discharge but it shall exhibit a capacity to recover and complete any interrupted function without loss or corruption of any control information or critical data following any temporary disruption.
Computer and peripheral hardware requirements
6.1 Critical memory requirements
6.1.1. Manufacturers shall ensure that critical data are recorded in at least two physically separate and distinct hardware devices (which may be of the same type), either within the machine or the local data logger (or both). This critical data record shall be retained on these devices until such time that at least the following data have been successfully transmitted to the local monitoring and
Government Notices 2024 control system:
a) all auditing meters;
b) current credits;
c) machine/game configuration data (for example, machine address, denomination);
and significant event information.
6.1.2 These devices shall be capable of being reliably updated at every critical memory change.
6.2 Programmable logical elements (if applicable)
All programmable logic elements that incorporate readinhibit fuses shall be programmed to prevent unauthorized reading or copying of these elements.
6.3 Program memory storage requirement (if applicable)
6.3.1 All ROMs (for example, EPROMs, CD-ROMs and PLDs) shall be clearly marked to identify the software and the revision level of the data stored in the devices.
6.3.2 All EPROMs (and PLDs that have erasure windows)
shall be fitted with covers over their erasure windows.
6.4 Circuit boards (if applicable)
Patch wires and track cuts may be present but shall be documented in the service manual in an appropriate manner.
6.5 Communication
Government Notices 2024 6.5.1 Ports for communication cabling shall be clearly and permanently labelled according to their function. [ check bullet numbering]
6.5.2 Ports for communication cabling (other than external ports used exclusively for auditing) shall be located within a secure area to prevent unauthorized access to the ports and to the attached cables.
6.5.3 Communication interfaces shall not present a hazard.
6.6 Video monitors and touch screens (if applicable)
Where used, video monitors shall not present a hazard.
6.7 Printers (if applicable)
The software shall register and react to any printer fault conditions and shall allow the machine to complete the printing of the current ticket, if possible, and then pause printing and display an appropriate on-screen message until the problem has been solved and rectified.
Software requirements
7.1 General 7.1.1. The following shall appear in all source code modules:
Government Notices 2024 a) the module name;
b) the version number;
c) the revision number; and d) a description of functions performed.
The TL shall ensure that the program or source code modules have not been modified.
7.1.2. Software media shall be clearly labelled and shall contain sufficient information to identify the version and modification level. The identification used is at the discretion of the supplier but shall strictly follow the supplier’s Identification system as detailed in the supplier's software configuration control procedures.
7.1.3. The LMCS and site data logger shall have a function or program that displays the current software version(s) installed on them.
7.1.4. All program source codes for site data loggers shall be made available for examination by the TL.
7.2 Verification of source code compilation
7.2.1. The party that submits software shall provide the wherewithal to demonstrate, or otherwise prove to the satisfaction of the TL, that the source code supplied compiles to the same executable code.
7.2.2. If redundant sections of code exist in the program, the supplier shall provide an indication of the areas of code which are redundant.
Government Notices 2024 NOTE One way of achieving this goal is to use compiler directives that omit sections of code (for example, if a particular compiler option is set or not set).
7.3 Validity checks
7.3.1. All devices that contain program memory or critical memory shall be validated by software.
7.3.2. All non-critical memory RAM shall be checked for corruption at each power up.
7.3.3. If a validity check fails, the software shall act in accordance with the requirements for error event handling (see 10.4)
7.4 Critical memory storage
7.4.1. To cater for disruptions that occur during the update process of critical memory, at any point in time during an update there shall exist sufficient information to allow the software to fully recover from such disruptions without loss of critical data.
7.4.2. The result of the critical memory validation shall be stored and kept always up to date (i.e., shall be updated after every instance of critical memory change).
7.4.3. When meters in critical memory are being updated, the software shall ensure that errors in one copy of the meter readings are not propagated to other good copies.
Government Notices 2024
7.5 Program memory storage
7.5.1. Labelling All program storage media shall be uniquely labelled, identifying the following:
the program name (and the software shell name, if applicable);
the name of the manufacturer;
the development number or the variation;
 the version number;
 the type and size of media; and (if applicable)
 the location in the machine (if critical).
7.5.2. Read/write storage 7.5.2.1 Superseded approved versions of programs may be held on the storage media. However, it shall be possible to clearly identify which files belong to which version of the program.
7.5.2.2 The method of changing to different versions of the program, including reversion to old versions, shall comply with the requirements of the GRA.
7.5.2.3 The operational software shall provide an integrity check method to verify that there are no additional or missing program or fixed data records/files on the storage device.
Government Notices 2024
7.5.2.4 There shall be an ability to conduct an integrity check independent of the device’s operational software to verify that there are no additional or missing program or data records/files on the storage device.
7.5.2.5 All methods of integrity checking shall have the ability to identify files/records that contain variable data and exclude them from the signature calculation.
7.5.2.6 The method of loading programs to the storage media (for example, disk file transfer or down-line load) shall comply with the requirements of the GRA.
7.5.3. Flash memory devices If the downloading of program data to reprogrammable memory program storage devices by means of the local monitoring and control system is implemented, it shall be protected from unauthorized reading, erasure or copying.
7.5.4. Loading programs to flash memory devices 7.5.4.1 If the downloading of programs into a reprogrammable memory device by means of the local monitoring and control system is implemented, the method of doing so and of verifying such programs shall be subject of evaluation.
Government Notices 2024 7.5.4.2 A reprogrammable memory program storage device shall be protected from unauthorized modification.
Modification shall only be permitted once the TL and the GRA are satisfied with the appropriate security measures (for example, if a high-voltage chip that allows modification of the reprogrammable memory devices is installed on the printed circuit board (PCB)). The method of securing the reprogrammable storage device shall be subject of evaluation on a case-by-case basis.
7.5.4.3 Before the termination of any programming operation on reprogrammable memory, each byte programmed shall be verified by a program comparison controlled by the programming device and shall report and record the comparison results for auditing purposes.
7.5.4.4 Only the actual program and fixed data required shall be written to the reprogrammable memory device.
7.5.5 Write-once read-many (WORM) program storage 7.5.5.1 A WORM (for example, CD-ROM) used as a program or fixed data storage device shall be written such that only the actual program and data required are written to the WORM.
7.5.5.2 The operational software shall provide an integrity check method to verify that there are no additional or missing program or data records/files on the WORM.
7.5.5.3 There shall be an ability to conduct an integrity check independent of the device’s operational software to
Government Notices 2024 verify that there are no additional or missing program or data records/files on the WORM (for example, inserting a CD-ROM in another PC which then conducts a full signature check and directory search check over the CD-
ROM space).
5          C5>3 .                           8. LMCS Functional requirements 8.1 Auditing information A report shall be available that lists all the registered users on the LMCS and the privilege level of each one.
8.2 Cash-out by printed ticket
A ticket request shall be rejected by the system if the device that generates the ticket security feature is not able to issue such a feature and the system shall initiate the appropriate error handling procedure.
NOTE A security feature includes any mark, attribute or element (for example, a ticket number) that is added or attached to the ticket in order to allow the ticket to be validated.
8.3 Clocks
8.3.1 There shall be an internal clock in the system that reflects the current time and date. The time of the clock
Government Notices 2024 shall be maintained to an accuracy better than 1,0 s over a 24 h period.
8.3.2. The clock shall be used at least for the following purposes:
a) time stamping of significant events and audit meter data;
b) time stamping of player transactions such as credit transfer to/from a machine;
c) time stamping of configuration changes; and d) ticket issuing transactions.
Time stamping shall be done at the time that the event occurred and at the time at which the event was added to the database.
8.3.3. The source, for example the system or Local server, shall be able to update all clocks in intermediary devices attached to the system to a synchronisation accuracy of 500 mili-seconds per 24 h period.
8.3.4. The system shall be able to update its own internal clock(s).
8.3.5. If dates and times are displayed, they shall be displayed in a consistent format.
8.3.5.1 If dates and times are displayed, they shall be displayed in a consistent in 24-hour format i.e.
dd.mm.yyyy:hh:mm:ss.
NOTE 1 This requirement does not apply to the date format on displays that are not accessible to the player, such as set-up screens.
8.3.6. Only 24-hour time formats are acceptable.
Government Notices 2024
8.3.7. Field separators within times shall be colons ( : )
or full stops (.). Time of day shall be given as MUT.
8.3.8. The LMCS shall be capable of synchronisation with a recognised Mauritius time reference, whether internal or external to the LMCS, in a secure manner and shall maintain the LMCS internal or system time to the required accuracy. The design and implementation methods of day, date and time stamping and time synchronisation and accuracy shall be confirmed by the TL. Inaccuracy or drift shall be permitted where a recorded break in communication between the source and node to be synchronised or corrected is logged. However, as soon as this communication is restored, all clocks must be synchronised and accuracy restored.
8.3.9. If attempts to synchronize clocks in intermediary devices attached to the system have failed three times then a significant event message shall be generated that shall include an identifier of the node, device or machine (if applicable) that failed to synchronise.
8.3.10. If attempts to synchronize the source, for example, the system or LMCS server, have failed three times then a significant event message shall be generated that shall include the internal clock time at which the third attempt was failed.
8.4 Electronic funds transactions
8.4.1. In a system that supports electronic funds transactions the following shall apply:
a) storage of electronic funds on the system shall be secured against invalid access or update by means of, at least, a password;
b) all electronic funds transactions shall be maintained in
Government Notices 2024 a system log;
c) inactive accounts reflecting moneys held in the system shall be protected against all forms of illicit access or removal by means of, at least, a password;
d) all electronic funds transaction shall be treated as critical data to be recoverable by the system after failure;
e) all electronic funds transactions shall be correctly updated to the storage media and the system; and f) the LMCS shall maintain a record of the EFT meter values for each EFT transaction, including any unsuccessful attempts to conduct such a transaction, for a minimum of seven days.
8.4.2 All meters shall be recorded by the local monitoring and control system as the event occurs. Meters shall be added to by fetching of the current value from memory, conducting an arithmetic add operation and storage of the result in memory. The step-incrementing of meters to the final value over some period is not permitted.
8.5 Central logging of information
8.5.1 Game play statistics, game play meter information, machine event data and machine configuration data (including configured games where applicable), as defined in the standards for the applicable machine, shall be held for each individual machine in the system for at least the current and previous year. This data may also be held in intermediate points in the local monitoring system.
Government Notices 2024 8.5.2 Provision shall be made on the system to log all significant events.
8.5.3 Calculated return to player statistics for each game shall be able to be maintained for at least the current and previous year.
8.5.4 Where a machine is unable to operate without the loss of any information (for example, metering, transactions or significant events) it shall immediately disable any further game play.
8.5.5 If a significant event has not already been logged (by the system or the machine) when deactivation occurs, the machine shall ensure that such an event is reported to the system as soon as possible.
8.5.6 To assist with service and fault diagnosis, the nature of the event shall be displayed.
8.6 Control of gambling equipment
8.6.1 The LMCS shall provide an interrogation program that enables comprehensive on-line searching of the significant event log for at least the current year and the previous year. The interrogation program shall be able to do a search based at least on the following:
a) date and time range;
b) machine unique ID number;
c) venue number; and d) significant event description(s).
Government Notices 2024 8.6.2. There may be a need to log onto the computer to execute external audit and interrogation programs. The password that the auditor/ Inspector uses shall give them read-only access to all data; (i.e. they shall have no ability to change anything on the production system whatsoever).
However, there should be sufficient space available to enable the auditor/inspector to write a data file or report on the read- only information.
8.6.3. The system shall provide read-only access for the auditor to perform the following tasks, where appropriate:
a) determine operational software revision;
b) view downloadable software percentage variations and games, where applicable;
c) perform signature checks; and d) verify that machines and other equipment are operational.
8.7 Backups and recovery
8.7.1. In the event of a failure whereby the system cannot be restarted in any other way, it shall be possible to reload the database from the last back-up point (for example, the previous night) and fully recover at least all of the following vital transactions:
a) significant events;
b) tickets generated or redeemed (or both), including current account balances;
c) account information including winnings, bets, cash deposits and cash withdrawals, PIN changes, expiry date and site where issued;
d) manual database updates;
Government Notices 2024 e) operator network reconfiguration, including addition of gambling equipment, deletion of gambling equipment, modification of gambling equipment (for example, card to coin, different denominations, new games), addition of sites, deletion of sites and line swapping;
f) meter statistics; and g) current system encryption keys.
8.7.2. There shall be at least two physical copies of each data file and system database on the system.
8.7.3. Backups of the system shall be able to be made on at least a daily basis. Mirrored disk copies are not adequate for these back-ups where the "mirrors" are controlled by the same CPU.
8.8 Encryption of stored data 8.8.1. Storage of PINs or passwords (or both) on the LMCS and site data logger shall be in an encrypted, nonreversible form. A person who reads the file that stores the PIN or password data (or both), should not be able to reconstruct the PIN or password (or both) from that data, even if he/she knows the creation algorithm.
8.8.2. The following information classes shall be encrypted (reversible) for storage for recovery purposes:
a) encryption/decryption keys; and b) seed information (for signature or RNG) that is not logically stored in a password protected area of the highest access level.
Government Notices 2024 8.8.3. The LMCS shall be able to identify and properly handle the situation where master resets have been performed.
8.8.4. The local monitoring and control system shall be able to determine the last valid meter readings that were stored within the specific machines before the master reset occurred.
8.8.5. The system shall perform reasonableness checks against the meter values that were last recorded automatically in order to highlight discrepancies.
8.9 Recording of game play statistics The system shall be capable of recording and storing statistics of significant events and game play activity as required by legislation (see foreword).
8.10 Recording of significant events Significant events shall be automatically logged by the LMCS as they occur. The format used for the storage of the significant event data shall include the following:
a) The date and time of the event.
b) The identity of the machine that generated the event.
c) The venue number or name, in cases where the system controls multiple gambling venues.
d) A unique code that defines the event. The codes may be text or numerals and shall include a brief text that describes the event in English.
Government Notices 2024 8.11 Security of the significant event log The software shall resist unauthorized access to or tampering with the significant events log by at least the following strategies:
access to the significant events data log shall be readonly and restricted by password security;
the only valid method of writing to the significant events log in the software shall be output sequential, i.e.
no random update methods are permitted; and it is mandatory that the significant event log and software shall be so structured that it is not possible for unauthorized modifications to remain undetected.
8.12 Storage of the significant event log 8.12.1. The specific significant events, regardless of the source of these events, shall be stored in the central repository. Events may be stored temporarily at intermediate points in the system but shall be written to the central repository as soon as possible.
8.12.2. It shall be possible to retrieve and report events and audit meter data in the chronological occurrence order.
8.12.3. These events may also be stored in subsidiary points of the monitoring system (for example, machines, local controllers, remote controller and regional computers).
8.13 System security requirements
Government Notices 2024 8.13.1 The system and site data logger of the monitoring system shall provide for security against illegal or unauthorized access.
8.13.2 Where PINs and passwords are used, they shall be able to be changed periodically.
8.13.3 The machine card reader shall not accept an illicit card or a card that is not authorized for use.
8.14 Permitted devices The system shall not transfer data to or gather data from any machine attached to the network unless the legitimacy of that device has been established.
Note: The intention is to ensure that all machines enrolment to the LMCS are registered/authorised by registered user of the system.
8.15 Transaction recording The system shall record all transactions received from machines with the time and date stamp of when the event occurred in a log file(s) or database.
Communication requirements
9.1 This clause refers to requirements and principles that apply to communication within a communication system’s network. It primarily refers to communication by the LMCS or its components with a machine, but also applies to communication between other components or devices (or both) that form part of the system.
Government Notices 2024
9.2 The generic term "protocol" shall be deemed to include the hardware interface, the line discipline and the message formats of the communication.
9.3 Where electronic data communication is used by the communication system, complete documentation of the network structure, message formats and protocols proposed shall be submitted to the TL for evaluation. The following shall apply:
a) all electronic data communication shall be protocol based and incorporate a scheme for the correction of errors;
b) all electronic data communication shall ensure that the data passed between nodes are verified for accuracy and completeness. The methodology used shall be fully documented; and c) all electronic data communication over the public switched telephone network (PSTN), dedicated leased lines supplied by a telecommunications provider, or private lines deemed by the TL to warrant data security, shall employ encryption. The encryption algorithm shall employ variable keys.
10 Data communication requirements 10.1 Remote control of machines Only control functions of machines that do not change
Government Notices 2024 outcomes of the game may be implemented. These control functions shall be clearly specified in the protocol documentation and the machine functional specification. It shall not be possible to change the outcome of a game by means of the communication system.
10.2 Communications failure and recovery
All machines shall be able to handle the following range of failures without loss of data:
a) failure of central computer LAN interfaces;
b) failure of the central LAN;
c) failure of central data communication interface devices;
d) failure of single data communication interface;
e) high data communication error rates on line;
f) a foreign or additional device placed on a LAN;
g) a foreign or additional device placed between LAN bridges, communication controllers, or on data communication lines between sites;
h) single data communication port failure on remote controller (if any);
i) LAN failure on regional or local controller (if any);
j) LAN failure on cashier terminal (if any); and k) data communication interface failure on a machine.
10.3 Accuracy of communications speed Where a user/operator requires communication to be implemented, such that more than one machine may communicate using the same transmission medium, each machine shall operate at an accurate and consistent baud
Government Notices 2024 rate, which shall ensure consistently accurate and error free communication (over and above the error checking and correction requirement).
10.4 Error detection
10.4.1 The low-level communication protocol shall cater for error detection and recovery equivalent to, at a minimum, a 32 bit CRC. Reliance on the error detection and correction capabilities of TCIP is not sufficient.
10.4.2 The data communication shall be able to withstand varying error rates from low to high. Data communication error generators might be used by the TL to verify this requirement.
10.4.3 All levels of the protocol shall be able to detect and discard duplicate messages unless full functionality of the communication system can be guaranteed otherwise.
10.4.4 Where critical data and information (for example, credits, metering information and information that pertain to a game outcome)
are transferred between microcontrollers, an error check shall be done on the transferal. This check shall be at least a CRC.
NOTE Parity checking or simple check sums are not adequate.
10.4.5 Where any data (for example, credits, metering information, activation/de-activation commands, information that pertains to a game outcome and error
Government Notices 2024 events) are transferred between a machine and an external device, such as components of a local monitoring and control system, an error detection and correction system shall be supported. Data errors shall be detectable to a minimum accuracy of 99,995 %.
10.5 Error detection and recovery All protocols shall use communication techniques that have proper error detection and recovery functions.
NOTE Output-only pulse based or "wiring harness" interfaces are not acceptable.
10.6 Message recovery The low-level protocol shall cater for recovery of messages when they are received in error or not received at all. The following requirements apply:
a) There shall be positive acknowledgement of all good data messages of a critical nature received;
b) If multiple messages have been sent it shall be clear which messages are being positively acknowledged;
c) Messages received in error shall initiate automatic retry query (ARQ) functions. Implementations may include negative acknowledgement (NAK) of messages received in error, window rotation schemes, timeout recovery, etc.;
and d) Secure messages (for example, credit transfer, significant events and signature results) shall not use the
"broadcast" interfaces.
Government Notices 2024 NOTE The above requirements are not applicable to broadcast or unconfirmed message types.
10.7 Flow control 10.7.1 The low-level protocol shall implement a method of flow control to enable the machine and its system/site data logger interface to slow down or temporarily halt the message flow from its partner at certain instances, unless full functionality of the communication system can be guaranteed.
10.7.2 Events may be queued at intermediate points of the communication system (for example, in a site data logger) or in the originating device (for example, the machine).
10.8 Higher level protocol The following are characteristics that shall apply to the higher-level communication protocol:
a) there shall be no restrictions placed on characters that might be included in messages passed to or from the higher to lower level;
b) the interface shall cater for messages of variable length, including those longer than the standard buffer size of the lower level; and c) a method of flow control shall be implemented to prevent loss of vital messages.
10.9 Layered protocol 10.9.1 The protocol shall be layered such that there are a minimum of two layers specified (i.e., low level and application level layers are a minimum requirement).
Government Notices 2024
10.9.2 Each layer shall not be dependent upon each other for recovery of errors (for example, the lowest level protocol shall not count on higher levels to resolve all communication errors).
10.9.3 Each layer shall cater for the possible loss of messages when restarts or other such events occur from one end or the other.
10.10 Message authentication in low level communication Unless full encryption is used on all messages, MACs shall be used with key message types, such as metering, to enable the communication system to determine when invalid modification to such messages has taken place.
Use of MACs may be considered as an alternative to encryption for all but the most secure message types (for example, password transmission).
10.11 Message framing in low level communication 10.11.1. The low-level communication protocol shall provide a clear and precise method of framing messages so that there is no chance of a partial message being acted upon by the receiver.
10.11.2. If the framing method involves the use of unique starting or ending characters (or both), a method of
"transparency" shall be implemented so that these characters can be sent as part of the data component of the message, and not interpreted as control characters. This
Government Notices 2024 requirement applies to data and error detection sequences such as CRCs.
10.12 Multi-dropping 10.12.1. Multi-dropping capability is required for all protocols that communicate with machines except those communication systems that use a single or dedicated communication interface for each machine.
10.12.2. Multi-dropping of multiple machines on a single communication line is acceptable provided that a) a unique method of identifying/addressing each legitimate component on the line is provided, either static or dynamic, b) adequate timeout facilities are provided, c) a method of identification and rejection of illegitimate components exists, d) a method is present to prevent or reduce the risk of simultaneous transmissions by the multi-dropped equipment (appropriate methods are polling, collision detection with random back-off restart times, token ring, etc.), e) the hardware interface requirements are met, f) adequate controls exist to prevent communication stoppage due to deadlock, and g) if the transmission speed is determined by a communication port of the device (for example, for asynchronous transmission), the protocol shall specify a maximum transmission speed (baud rate) tolerance within which devices shall operate in order to prevent deterioration of the performance of the line.
Government Notices 2024 10.13 Period meters If the system uses period meters (for example, for performing cash or banknote clearances), these may only be cleared after a master reset or upon activation of some planned, external intervention (for example, a drop box door open signal or a cash clearance signal).
10.14 Software meters 10.14.1 The following requirements for the protocol exist for meters implemented in the software:
a) the protocol shall clearly state the method of storage for each kind of meter;
b) the protocol shall clearly state the unit of measure for each meter (for example, cents or counter); and c) the protocol shall provide for sufficient width to ensure that no overflow can occur without its being noticed by the monitoring system.
10.14.2 Meters forwarded by a machine shall always be reconcilable relative to the other meters. For example, this might require an appropriate locking mechanism to prevent imbalances during such events as game play, money in and money out.
10.15 Restart or recovery of communication The following are requirements for the restarting or recovery of communication messages:
a) the higher-level protocol shall employ technique(s) (for example, end to end acknowledgement) such that it shall not lose messages, regardless of whether the higher or lower level restarts communication; and
Government Notices 2024 b) the higher level protocol shall employ technique(s) (for example, transmission numbers), such that repeated messages are identified and discarded, even when one end or the other restarts.
NOTE These requirements do not apply to unsecured messages (for example, broadcast messages).
10.16 Simulator If a simulator is provided to enable development of the protocol in machines and other gambling equipment that interface with the protocol and assist in the testing of the machines by other suppliers, the TL and the GRA, then the simulator shall:
a) adequately support and execute all transactions and message types that are used by the protocol;
b) have a function to thoroughly check every requirement, behaviour, function or feature the protocol dictates;
c) run on standard, freely available equipment such as a personal computer or the equivalent; alternatively, the supplier shall loan, on request, suitable hardware on which the simulator can operate to suppliers of machines;
and d) be provided, together with all relevant documentation, on request to all users.
10.17 Data storage, Data protection and data integrity 10.17.1 The means of data storage shall be designed and implemented to automatically and continuously ensure that all mandatory data is stored without alteration and integrity of the data is continuously validated by the
Government Notices 2024 system. The critical data referenced is as follows:
a) Metering and transactional data, b) Significant Events, c) Critical Data, d) System security and system management data, including time synchronization data.
NOTE “Qualify Time Synchronization” 10.17.2 The system should be able to detect and report incidents of soft meters inconsistent movement.
Note: If the machine has reported a value of any meter that is lower than the previously reported meter, the system should be able to detect such behaviour and report a significant event. The system significant event should list the machine number and the values resulted to the inconsistency.
10.17.3 Modification of stored data received from Gaming machines is prohibited. The only method of writing data associated to the machines should only create an adjustment entry with reason for the entry, date of the entry and the name of the user who created the adjustment.
Significant events requirements 11.1 General
11.1.1 This clause provides a summary of the significant events. In the case of each significant event, the type of event (relative to requirements for deactivation and reactivation) is indicated. Each of the significant events
Government Notices 2024 shall be tested during the formal acceptance tests.
In the following list, four types of significant event are defined:
a) type 1: information only (no deactivation);
b) type 2: events that lead to automatic deactivation but also allow for immediate automatic reactivation when the problem is solved (for example, authorized door open);
c) type 3: events that lead to automatic deactivation and require manual reactivation; and d) type 4: events that lead to automatic deactivation and require manual reactivation, but only after authorization in accordance with procedures defined by the GRA.
To some significant events a suffix "/R" is appended, which means that the event has to be reported by the local monitoring and control system in the daily Type 4 Events Report. Note that not all events with this description are type 4 events. By definition, all type 4 events shall be reported.
NOTE The phrase "manual reactivation" is understood to include closing of the logic door (if necessary) or turning of a reset key.
11.1.2 The below described significant events are generated by the machines, when applicable, and sent to the LMCS. The LMCS must be capable of receiving and storing them in a database(s).
11.2 machine/terminal events
11.2.1 Configuration change (type 4)
Government Notices 2024 Change of denomination, switches or jumpers, etc The machine shall detect and report any configuration changes made to the device (even if the power is off when this occurs or the machine is not able to communicate with the system) and pass it to the system before game play is reactivated.
Any deviation to the configuration should result in manual re-verification and consequent reactivation of the device.
NOTE 1 It is acceptable if the machine only detects the changes when restarting.
NOTE 2 Reportable changes include any change to any configuration that alters the metering or the game outcome or the RTP of the game. Changes that need not be reported include, for example, the sound, the tower light, settings that might enable or disable a peripheral, or changes to the visual aesthetics of the machine.
11.2.2 Master reset (type 4)
Intentional manual memory clear of all non-volatile memory of a machine has occurred.
11.2.3 Error detected in either volatile or non-volatile memory (type 4)
Failure of internal test.
The failure of some test(s) means that the machine cannot function correctly, in which case it shall disable itself
Government Notices 2024 immediately after reporting the event to the local monitoring and control system (if possible).
Portable memory shall be treated as volatile memory and shall be stored within the logic area.
11.2.4 Logic area access (type 4)
Opening of the logic area door.
The machine shall detect the opening of the logic area door (or access to the logic area).
11.2.5 Logic area closed (type 1)
A sensor registers that a logic door has been closed.
11.2.6 Power on (type 1)
AC power is applied to the device and power is successfully restored and the device can operate.
11.2.7 Enter test/audit mode (type 2)
If the machine has a test mode or special staff/audit mode, a significant event shall be signaled when such mode is entered.
11.2.8 Exit test/audit mode (type 2)
If the machine has a test mode or special staff/audit mode, a significant event shall be signaled when such mode is exited.
Government Notices 2024 11.2.9 "Coin in tilt" and "Coin out tilt" (type 2)
Sensors in the coin path shall indicate when a coin is jamming the path.
11.2.10 CDD empty/malfunction (type 2)
11.2.11 "CDD runaway", "coin out tilt" or "extra coin(s) paid" (type 2)
One or more coins are improperly paid by the CDD.
11.2.12 General enclosure access (type 2)
Opening of outer enclosure door, excluding the drop box door.
This message shall be sent by the machine if it has noticed any interference, such as the changing of counters or insertion of coins, while this door is open.
When the message is sent, the local monitoring and control system shall add the staff identification to the event message. If no identification is available, the message shall be tagged as an unauthorized access by the local monitoring and control system.
11.2.13 Drop box door open (type 1)
Opening of drop box door.
When the message is sent, the local monitoring and control system shall add the staff identification to the
Government Notices 2024 event message. If no identification is available, the message shall be tagged by the local monitoring and control system as an unauthorized access.
11.2.14 Enclosure door closed (type 2)
A sensor registers that a door has been closed.
11.2.15 Cancel credit (type 2)
Any incident of a manual cancel credit (for example, due to book/hand pay) shall indicate a significant event. The value of the credits shall be included in the significant event report.
11.2.16 Low memory back-up battery (type 4)
The voltage that is produced by the battery or another device for maintaining the contents of RAM is approaching a level below which the memory cannot be maintained for a minimum of 72 h without mains power and data might be lost or corrupted.
11.2.17 Coin interference (type 2/R)
External interference with a coin/token acceptor or validator.
This refers to coin yo-yo, stringing, etc.
11.2.18 Reel error (type 2)
Government Notices 2024 A reel position does not agree with software control.
11.2.19 Banknote receptacle is removed (if the banknote storage area uses a receptacle) (type 2)
The machine shall automatically disable itself, after reporting the event to the local monitoring and control system.
11.2.20 Software validation or signature failure (type 3)
It is assumed that modification or unauthorized reading (or both) of the contents of the restricted components of the machine or loading of unapproved software (or both)
could have occurred.
The machine shall be manually reactivated after the GRA audit procedures (if any) are satisfied.
NOTE Equipment in a casino environment is not required to be capable of doing signature checking in response to a request from the LMCS.
11.2.21 Enter demonstration mode (type 2/R).
Where demonstration mode is permitted by the legislation, and the machine enters this mode, it shall create and transmit a type 2/R event.
11.2.22 Exit demonstration mode (type 2/R)
Government Notices 2024 Where demonstration mode is permitted by legislation, and the machine exits this mode, it shall create and transmit a type 2/R event.
11.2.23 Printer failure (type 2)
The software shall register a printer fault.
11.2.24 Communication failure (type 2/R)
Failure of communication link between the machine and the next point in the monitoring system.
Failure is defined as the inability to send messages to or, where applicable, to receive messages from the local monitoring and control system.
11.2.25 Failure of internal time synchronisation within the LMCS (type 2/R)
An attempt to synchronise the time within the LMCS has failed.
The event message includes an identifier of the node, device or machine (if applicable) that failed to synchronise.
11.2.26 Failure of time synchronization with the MUT reference (type 2/R)
Government Notices 2024 An attempt to synchronise the system time with the external MUT reference has failed.
The event message includes the system time at which the attempt failed to synchronise.
11.2.27 EFT transfer failure to or from EGM (Type 2/R).
The actual time that the event occurred and the value of the failed transaction
11.2.28 Time and date inconsistencies (type 1)
When there is discrepancy between the current record's date and time stamp and the previous record's date and time stamp
11.3 Player/staff cards
11.3.1 Unauthorized staff PIN (type 1/R)
Incorrect PIN entered three times consecutively with a staff machine card.
The system shall ensure that the card is blocked from any further use.
NOTE It is not necessary to disable the machine or the player interface.
Government Notices 2024
11.3.2 Unauthorized player PIN (type 1)
Incorrect PIN entered three times consecutively with a player card.
The system shall ensure that the card is blocked from any further use.
NOTE It is not necessary to disable the machine or the player interface.
11.4 Banknote acceptance
11.4.1 Banknote reject state (type 1)
The machine shall report banknote reject events to the local monitoring and control system.
11.4.2 Banknote acceptor mechanism is disconnected (type 1).
11.5 Large win events
11.5.1 Any award, other than a progressive award, that results in the lock-up of the machine (type 3)
11.5.2 The value of the award shall be reported.
NOTE It is acceptable to enter the value into the system manually.
Government Notices 2024 11.5.3 Progressive award or random win (type 2/R)
The value of the award shall be reported.
11.5.4 Progressive controller faulty or disconnected (type 2/R)
When the controller for a progressive award fails, all the relevant machines shall be disabled until the problem is rectified.
Government Notices 2024
