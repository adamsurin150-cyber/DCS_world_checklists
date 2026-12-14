import streamlit as st
import time
if 'reset_counter' not in st.session_state:
    st.session_state.reset_counter = 0


#setting up the site
st.set_page_config(page_title = 'DCS world Checklist')
st.title('DCS Interactive Checklists')
st.write('Select your aircraft and folow the procedures to complete your checklist.')

#data, if TEST it shows only if yos selected ... with TESTS
checklist_data = {
    'F-16C Viper':{
        '1. Before Start': [
            'MAIN PWR - BAT',
            'FLCS PWR TEST SW - TEST/OFF',
            'MAIN PWR - MAIN PWR',
            'EPU GEN/LGTS - OFF',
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
            'TEST: TRIM HAT SW - TEST/NO MOTION',  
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
            'NWS - ON'
        ],
        '4. BEFORE TAKE OFF ': [
            'FLAPS - NORMAL',
            'TRIM NEEDLES - CENTERED',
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
                   'AT 70 KNOTS ↓',
            'NWS - OFF',
              'AT VR-10KT(MILITARY PWR) OR VR-15KT(A.B. PWR)↓',            
            'PITCH - 8° TO 12°'
        ],
        '5. After Takeoff': [
            'GEAR - UP',
            'LIGHTS - AS REQ.',
            'PITCH - 15°',
              'Climb with 350 KT to 10.000FT',
            'RADAR - ON & SET'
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
            'TEST: LAMP TEST - PERFORM',
            'MASTER CAUTION - PRESS',
            'RADIO ALTIMETER - BUG 200/TST',
            'TEST: AEKRAN TEST - PERFORM',
            '(OBSERVE THE AEKRAN TEST INITIATE)',
            'FUEL QTY - CHECK',
            '(BLW CHECK "WP-AD" AND "BEACONS #1" LAMPS ON)',
            'NAV SYSTEM - ACTIVATED',
            'GYROs MAIN/STBY - CHECK',
            'GYRO - MAIN',
            'HSI MAIN COURSE - SET',
            'HSI COURSE - AUTO',
            'OXY MIX-100% - MIX',
            'NAV SYSTEM INITIALIZ - FAST PREP ON',
            'COMM RADIO - ON'
        ],
        '2. Start':[
            'ON BOARD RECORDING - ON',
            'CANOPY - CLOSE',
            'EJECTION HANDLE - ARMED',
            'START-UP MODE SW - START BOTH',
            'THROTTLES - IDLE',
            'GND START BUT - PRESS',
            '(MONITOR START & WAIT RPM STABLE 58-72% )',
            'GROUND POWER - OFF'
        ],
        '3. AFTER START': [
            'PITCH/AILERON/RUDDER TRIM - CHECK',
            'AFCS - ON',
            'ASCS SELF TEST - IN PROGR.',
            'COC FAIL & NO COC RESERVE LTGs - OFF',
            'PITOT HEAT - ON',
            'VOICE WRN SYS TEST - OK',
            'ADF/RADIO ADF/RSBN AS REQ.',
            'RHAW(SPO-15LM RWR) - ON',
            'IFF - ON',
            'AFCS BIT - COMPLETE',
             '(DO NOT MOVE FLT CTRLS DURING AFCS PBIT)',
            'FLAPS/SLATS - CHECK & UP',
            'ACS & WEAPON CBs - ON',
            'AEKRAN CALL BUT - PRESS',
             '(PRESS AEKRAN UNTIL "QUEUE" OFF AND "MEMORY" ON)',
            'WHEEL CHOCKS - REMOVE'
        ],
        '4. TAXI': [
            'TAXI LGT - AS REQ.',
            'RPM - 72-75%',
            'NOSE WHEEL STEERING BUT - AS REQ.',
             '(FOR SHARP TURNS PRESS THE NOSE WHEEL BUT & HOLD)'
        ],
        '5. TAKEOFF':[
            'FLAPS/SLATS - T.O',
            'TRIMs - NEUTRAL',
            'BRAKES TRIGGER - PRESS',
            'THROTTLE - MAX.',
             '(CHECK EGT/RPM DIF. < 4%)',
            'BRAKES TRIGGER - RELEASE',
                '(FOR A.B. TAKEOFF)',
            'A.B. DENT LOCK/THROTTLE - UNLOCK/A.B.',
            'STICK - NEUTRAL',
             '(STICK AFT AT 125-135 KT)',
            'STICK - AFT',
             '(PUT THE HORIZON RIGHT ABOVE THE IR SENSOR)',
                '(PITCH ON HUD 8-10°)'
        ],
        '6. AFTER TAKEOFF': [
             '(RETRACT THE GEAR AT 32...50 FT & SPEED < 220 KT)',
            'GEAR - UP',
             '(RETRACT THE FLAP AT 350 FT)',
            'FLAP - UP',
             '(CLIMB SPEED AT 270 KT)',
            'ENGINE RPM - 83-85%',
            'SPEED - 270 KT'
        ],
    },
    'L-39C/ZA ALBATROS':{
        '1. START':[
            'WHEEL CHOCKS - PLACE',
            'BATTERY - BATTERY',
            'INVERTER I - ON',
            'INVERTER II - ON',
            'ENGINE MASTER - ON',
            'RADIO - ON',
            'FLT RECORDER - ON',
            'FUEL QUANTITY - CHECK',
            'APU (TURBO) - START',
            'TEST: RKL-41 (NDB) - ON & TUNED',
            'TEST: RSBN-5S (LDG CHN) - ON & TUNED',
            'TEST: ZDV-30 (FIELD ALT) - SET',
            'GC SWITCH (MC pos) - N',
            'R-832M (COMM CHN) - SET',
            'ENGINE - START',
             '(WITHIN 3 TO 6 SEC.)',
            'THROTTLE - IDLE',
            'APU (TURBO) - STOP',
            'GENERATOR MAIN - ON',
            'GENERATOR EMERG - ON',
            'WING TANKS (IF FUEL>68%) - ON',
            'CANOPY - CLOSE',
            'AIR COND LEVER (ECS) - FWD',
            'OXYGEN - ON',
            'PITOT - ON',
            'FLAP - T.O.',
            'ELEV TRIM - 2 AFT',
            'ELEV TRIM (NO STORES) - NEUTRAL',
            'AILERON TRIM - NEUTRAL',
            'SPEED BRAKES - IN',
            'FLT CTRLS - CHECK',
            'SIGNAL LIGHTS - CHECK',
            'WHEEL CHOCKS - REMOVE',
            'LDG/TAXI LIGHTS - ON'
        ],
        '2. AFTER TAKEOFF': [
            'GEAR - UP',
            'FLAP - UP',
            'LDG/TAXI LIGHTS - OFF'
        ]
    }
} 
aircraft_images = {
    'F-16C Viper':
    'https://imgs.search.brave.com/jHpqrI2cgfp7pZXzdXjS3QgRAgiTIPtBL7n443g5CTo/rs:fit:500:0:1:0/g:ce/aHR0cHM6Ly9maWxl/cy5kaWdpdGFsY29t/YmF0c2ltdWxhdG9y/LmNvbS91cGxvYWQv/dXNlcmZpbGVzLzJi/My9vdWM1ZjB0OWpi/OGhra3hiZ20yMGs1/d25odnpjMTQ3ci9T/Y3JlZW5fMjYxMDEw/XzA4MzEzNS5qcGc',
    'MIG-29A Fulcrum':
    'https://imgs.search.brave.com/JQkp85804mVaWzO8Ob2xWrnmErHOd8EcXYWfUNpkxv0/rs:fit:500:0:1:0/g:ce/aHR0cHM6Ly9zaGFy/ZWQuZmFzdGx5LnN0/ZWFtc3RhdGljLmNv/bS9zdG9yZV9pdGVt/X2Fzc2V0cy9zdGVh/bS9hcHBzLzMxNjQ4/NzAvYzUxOTRlNGYy/NjU0OTYwODRhYTdi/MmIzMjI3MGViYTQx/YWFjZjZhMy9zc19j/NTE5NGU0ZjI2NTQ5/NjA4NGFhN2IyYjMy/MjcwZWJhNDFhYWNm/NmEzLjE5MjB4MTA4/MC5qcGc_dD0xNzU4/MjcyNTEw',
    'L-39C/ZA ALBATROS':
    'https://imgs.search.brave.com/urkGdh2Y9SNwPJogMFyeys1_DGfPvpzXM_xfQyYm5KQ/rs:fit:500:0:1:0/g:ce/aHR0cHM6Ly9pbWFn/ZXMuZzJhLmNvbS80/NzB4Mjc2LzF4MXgw/L2Rjcy1sLTM5LWFs/YmF0cm9zLWtleS1n/bG9iYWwtaTEwMDAw/MDExMTY1MDAxLzU5/MGVjNDhlYWU2NTNh/ZTBmYTJkZDg0Nw'
}



#UGH THAT WAS LOOOONG, NOW THE SIDE PANEL
st.sidebar.header('Settings')
if st.sidebar.button('Reset Checklist'):
    st.session_state.reset_counter += 1
    st.rerun()
selected_plane = st.sidebar.selectbox('Select Aircraft:', list(checklist_data.keys()))
include_tests = st.sidebar.checkbox('Include TEST steps', value = True)

import streamlit.components.v1 as components
st.sidebar.write('---')
st.sidebar.subheader('Cold Start Timer')

if 'start_time' not in st.session_state:
    st.session_state.start_time = 0.0
if 'timer_running' not in st.session_state:
    st.session_state.timer_running = False
if 'elapsed_time' not in st.session_state:
    st.session_state.elapsed_time = 0.0
if 'timer_nonce' not in st.session_state:
    st.session_state.timer_nonce = 0

if st.sidebar.button('Start / Reset Timer'):
    st.session_state.start_time = time.time()
    st.session_state.timer_running = True
    st.session_state.elapsed_time = 0.0
    st.session_state.timer_nonce += 1

if st.sidebar.button('Stop timer'):
    if st.session_state.timer_running:
        st.session_state.elapsed_time = time.time() - st.session_state.start_time
        st.session_state.timer_running = False
        st.session_state.timer_nonce += 1
        st.rerun()

if st.session_state.timer_running:
    elapsed = time.time() - st.session_state.start_time

    timer_html = f'''<div style='font-family: sans-serif; font-size: 16px; color: #000000;'>
      Time: <span id='timer' style='font-weight: bold; color: #ff0000;'>{elapsed:.1f}</span> seconds
      </div>
      <script>
      var startTime = Date.now() - {elapsed * 1000};
      setInterval(function() {{ var now = Date.now();
      var diff = (now - startTime) / 1000;
document.getElementById('timer').innerText = diff.toFixed(1);
      }}, 100);
    </script>
    <!-- nonce:
    {st.session_state.timer_nonce}-->
    '''
    with st.sidebar:
        components.html(timer_html, height=40)

else:
    stop_html = f'''
    <div style='font-family: sans-serif; font-size: 16px; color: #000000;'> 
    Time: <span style='font-weight: bold; color: #ff0000;'>{st.session_state.elapsed_time:.1f}</span> seconds
    </div>
    '''
    with st.sidebar:
        components.html(stop_html, height = 40)
    



st.sidebar.write('---')
st.sidebar.write('Fly Safe Aviator!')

#Rendering logic
st.header(f'{selected_plane} Checklist')
st.image(aircraft_images[selected_plane], use_column_width=True)

progress_text = 'Operation in progress. Please complete all steps'
my_bar = st.progress(0, text=progress_text)

plane_checklist = checklist_data[selected_plane]

all_checked = True
total_items = 0
checked_items = 0

for phase_name, items in plane_checklist.items():
    st.subheader(phase_name)

    for item in items:
        if not include_tests and item.startswith('TEST:'):
            continue
        if item.startswith(('(', 'AT')):
            st.caption(item)

        else:

            display_text = item.replace('TEST: ', '')

            is_checked = st.checkbox(display_text, key=f'{selected_plane}_{phase_name}_{item}_{st.session_state.reset_counter}')


               
            total_items +=1
            if is_checked:
                checked_items += 1
            else: 
                all_checked = False

            if total_items > 0:
                progress = checked_items / total_items
                my_bar.progress(progress, text=f'Checklist completion: {progress*100:.0f}%')




#final status
st.write('---')
if all_checked:
    st.success('All Checks Complete. Cleared For Takeoff!')
    st.balloons()
else:
    st.info('Checklist Incomplete. you will probably fly but i would recheck the importatnt switches')
