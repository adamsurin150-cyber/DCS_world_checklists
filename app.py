import streamlit as st

#setting up the site
st.set_page_config(page_title = 'DCS world Checklists')
st.title('DCS Interactive Checklists')
st.write('Select your aircraft and folow the procedures to complete your checklist.')

#data, if TEST it shows only if yos selected ... with TESTS
checklist_data = {
    'F-16C Viper':{
        '1. Before Start': [
            'MAIN PWR - BAT',
            'FLCS PWR TEST SW - TEST/OFF',
            'MAIN PWR - MAIN PWR',
            'EPU GEN/LGST - OFF',
            'CANOPY - CLOSE/LOCK',
            'PARKING BRAKE - SET'

        ],
        '2. START': [
            'JSF SW - START 2 (when eng 20 % & sec off: ↓)',
            'THROTTLE - IDLE (monitor engine parameters and hyd oil press off )'

        ],
        '3. AFTER START': [
            'JFS SW - CHECK OFF',
            'OXYGEN - NORMAL/NORM/ON',
            'TEST: PROBE HEAT SW - PROBE HEAT',
            'TEST: PROBE HEAT SW - TEST',
            'TEST: PROBE HEAT SW  - OFF',
            'TEST: FIRE/OVERHEAT - TEST',
            'TEST: MALF & IND LGST - TEST',
            'AVIONICS SWs - ALL 6 ON',
            'MIDS LVT - ON',
            'EGI/INS - ALIGN',
            'C&I KNOB - UFC',
            'TEST: LDG GEAR - DOWN/ 3 GREEN',
            'TEST: SPEEDBRAKES - CHECK',
            'ADI(SAI) - UNCAGE',
            'LEFFT HDPT SW - AS REQUIRED',
            'RIGHT HDPT SW - AS REQUIRED',
            'FCR SW - FCR',
            'RDR ALT SW - RDR ALT',
            'TEST: ENG SEC CTRL - CHECK(SEC/PRI)',
            'FLCS - CYCLE/CHECK',
            'TEST: FLCS BIT - BIT/OFF',
            'TEST: FUEL QTY - TEST/NORM',
            'TEST:DIGITAL BACKUP SW - BACKUP/OFF',
            'TEST: TRIM/AP DISC - DISC',
            'TEST: TRIM HAT SW - TEST/NO MOTION'  
            'TEST: TRIM/AP DISC - NORM',
            'TEST: TRIM HAT SW - TEST/MOTION',
            'TEST: MPO - TEST',
            'TEST: EPU - TEST',
            'TEST: EPU/GEN TEST SW - OFF',
            'IFF ON & SET',
            'EXT.LGST - AS REQ',
            'EW/RWR/JMR - ON',
            'CONFIG - CAT I/CAT III',
            'LSR CODE - SET',
            'BINGO - SET',
            'TACAN/ILS - ON & SET',
            'ALTIMETER - SET',
            'EGI/INS - NAV',
            'NWS - ON',
        ]
        '4. BEFORE TAKE OFF ': [
            'FLAPS - NORMAL',
            'TRIM NEEDLES -CENTERED',
            'ENGINE CTRL - PRI',
            'SPEEDBRAKE - CLOSED',
            'FUEL PANEL - NORMAL',
            'OXYGEN - ON',
            'EJECTION SEAT - ARMED',
            'PROBE HEAT - ON',
            'RADAR - ON',
            'THROTTLE - 90%',
            'BRAKES - RELEASE',
            'THROTTLE - MIL. OR A.B.',
                   'AT 70 KNOTS ↓'
            'NWS - OFF',
              'AT VR-10KT(MILITARY PWR) OR VR-15KT(A.B. PWR)↓'            
            'PITCH - 8° TO 12°'
        ],
        '5. After Takeoff': [
            'GEAR - UP',
            'LIGHTS - AS REQ.',
            'PITCH - 15°',
              'Climb with 350 KT to 10.000FT',
            'RADAR - ON & SET',
        ]
    },
    'MIG-29A Fulcrum': {
        '1. Before Start': [
            'WHEEL CHOCKS - PLACE',
            'GROUND POWER - ON',
            'BAT-GND SUPPLY - UP/ON',
            'TEST: VOLTAGE CHECK - 28V±0.5V',
            'ELECTRICAL PWR SWs - ALL UP',
            'NAV/GYROs STBY+MAIN SWs - UP/ON',
            'ACFT SYS SW - UP/ON',
            'TEST: CHRONOGRAPH - 30 - 40 SEC.',
            '(BLW. PRESS BOTH BUTTONS FOR 10-15 SEC.)',
            'MAG HGD SLAVE+COMP ZERO BUT - PRESS',
            'NAV. MODE OPER/PREPARE - OPER',
            'TEST: LAMP TEST - PRESFORM',
            'MASTER CAUTION - PRESS',
            'RADIO ALTIMETER - BUG 200/TST',
            'TEST: AEKRAN TEST - PERFORM',
            '(OBSERVE THE AEKRAN TEST INITIATE)',
            'FUEL QTY - CHECK',
            '(BLW CHECK "WP-AD" AND "BEACONS #1 LAMPS ON)',
            'NAV SYSTEM - ACTIVATED',
            'GYROs MAIN/STBY - CHECK',
            'GYRO - MAIN',
            'HSI MAIN COURSE - SET',
            'HSI COURSE - AUTO',
            'OXY MIX-100% - MIX',
            'NAV SYSTEM INITIALIZ - FAST PREP ON',
            'COMM RADIO - ON',
            

