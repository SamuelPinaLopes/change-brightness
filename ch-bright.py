import sys
import datetime
import time
import subprocess


""" VARIABLES """
cont = int()
max_value_bgt = open('/sys/class/backlight/intel_backlight/max_brightness', 'r').read()
current_brightness = str()


""" FUNCTIONS """
def get_flags():
    if len(sys.argv) > 0:
        # check for each flag you have
        for flag in sys.argv[1:]:
            # if flag is to set something
            if flag[:-( len(flag)-6 )] == "--set=" or flag[:-(len(flag)-3)] == "-s=":
                subprocess.Popen(["brightnessctl", "set", "20%"])
            elif flag == '--restore' or flag == '-r':
                subprocess.Popen(["brightnessctl", "set", f"{ open('/sys/class/backlight/intel_backlight/actual_brightness', 'r').read() }%"])
    else:
        return

def get_crrnt_bgt():
    return open('/sys/class/backlight/intel_backlight/actual_brightness', 'r').read()


""" MAIN PROGRAM """
get_flags()

while True:
    # wait a little
    time.sleep(0.6)
    # get the current time in your laptop
    current_brightness = get_crrnt_bgt()
    # check time
    time_now = datetime.datetime.now()
    # decreasing screen brightness
    if (time_now.hour >= 20 and time_now.minute >= 30 or time_now.hour <= 6) and (int(current_brightness) / int(max_value_bgt)) * 100 > 10:
        # set the brightness
        subprocess.Popen(["brightnessctl", "set", "10%"])
    elif time_now.hour == 19:
        subprocess.Popen(["brightnessctl", "set", "20%"])
