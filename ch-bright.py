import datetime
import time
import subprocess


""" VARIABLES """
max_value_bgt = open('/sys/class/backlight/intel_backlight/max_brightness', 'r').read()
current_brightness = str()


""" FUNCTIONS """
def get_crrnt_bgt():
    return open('/sys/class/backlight/intel_backlight/actual_brightness', 'r').read()


""" MAIN PROGRAM """

while True:
    # wait a little
    time.sleep(0.6)

    # get the current time in your laptop
    current_brightness = get_crrnt_bgt()
    
    # check time
    time_now = datetime.datetime.now()
    
    # decreasing screen brightness
    if time_now.hour == 19 and time_now.minute >= 30 and (int(current_brightness) / int(max_value_bgt)) * 100 > 15:
        subprocess.Popen(["/usr/bin/brightnessctl", "set", "10%"])
    elif time_now.hour == 20 and time_now.minute >= 0 and (int(current_brightness) / int(max_value_bgt)) * 100 > 10:
        subprocess.Popen(["/usr/bin/brightnessctl", "set", "5%"])
    elif time_now.hour == 20 and time_now.minute >= 30 and (int(current_brightness) / int(max_value_bgt)) * 100 > 1:
        subprocess.Popen(["/usr/bin/brightnessctl", "set", "1"])