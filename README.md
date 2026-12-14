# DCS World Interactive Checklists

An interactive web app for DCS (Digital Combat Sim.) that helps pilots follow pre-flight, startup, taxi, takeoff and landing checklists for multipe aircraft.

# Description
In DCS, following startup procedures is quite important (when you dont remember them), i find reading pdf kneeboards slow and easy to lose track of.
So i build this project as an interactive digital kneeboard that runs directy in the browser.

The app suports three aircraft: F-16C Viper, Mig-29A Fulcrum and L-39C/ZA Albatros.
Each one has detailed checklists split into phases. 
Users can check off completed steps, toggle optional Tests procedures (only some, some are important) on or off, see small captions for notes/condition and track completion with a progress bar. 
It also includes a timer for timing startup procedures a reset and a stop button. Ane one more: Changing images showing the aircraft you choose.

# Screenshot
<img width="1918" height="915" alt="Snímka obrazovky 2026-12-14 155842" src="https://github.com/user-attachments/assets/001dd0fa-ed81-4b79-86c4-56103ad9a58a" />

# Live Demo
--> https://f698e3a4.dcs-checklists.pages.dev/

# Dependencies
- Python 3.8 or higher (for running localy with streamlit)
- Streamlit ('pip install streamlit')
- Any modern web browser (chrome, brave,... for the hosted cloudfare version)

- # Installing
- To run the source code locally:
- 1. Clone this repository to your pc.
  2. Open a terminal in the project folder.
  3. Install the required library:
     '''bash
  py -m pip install streamlit
# Run Locally
py -m streamlit run app.py

# Licence
This project is licensed under the MIT License - see the LICENSE file for details
