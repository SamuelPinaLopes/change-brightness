import datetime
import time
import subprocess

""" VARIABLES """
cont = 0
decrease_value = 10
current_brightness = open('/sys/class/backlight/intel_backlight/actual_brightness', 'r').read()
""" FUNCTIONS """

def get_flags(current_bgt):
    import sys
    if len(sys.argv) > 0:
        for flag in sys.argv[1:]:
            # if flag is to set something
            if flag[:-( len(flag)-6 )] == "--set=" or flag[:-(len(flag)-3)] == "-s=":
                subprocess.Popen(["brightnessctl", "set", "20%"])
            elif flag == '--restore' or flag == '-r':
                subprocess.Popen(["brightnessctl", "set", f"{current_brightness}%"])
    else:
        return


""" MAIN PROGRAM """

get_flags(current_brightness)

while True:
    # get the current time in your laptop
    current_brightness = open('/sys/class/backlight/intel_backlight/actual_brightness', 'r').read()
    # wait a little
    time.sleep(0.6)
    # check time
    time_now = datetime.datetime.now()
    # decreasing screen brightness
    if time_now.hour >= 20 and time_now.minute >= 30 or time_now.hour <= 6:
        # decrease in "fade"
        for loop in range(2):
            subprocess.Popen(["brightnessctl", "set", f"{decrease_value}%-"])
    
    if cont == 50:
        break
    else:
        cont+=1