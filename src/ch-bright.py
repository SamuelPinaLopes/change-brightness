import datetime
import time
import subprocess



""" VARIABLES """
max_value_bgt = open('/sys/class/backlight/intel_backlight/max_brightness', 'r').read()
current_brightness = str()
initial_bgts = str()



""" FUNCTIONS """
def get_crrnt_bgt():
    return open('/sys/class/backlight/intel_backlight/actual_brightness', 'r').read()

def restore_bgt(flag="--none"):
    if flag == "--init":
        initial_bgts = get_crrnt_bgt()
    elif flag == "--restore":
        subprocess.Popen(["/usr/bin/brightnessctl", "set", initial_bgts])



""" MAIN PROGRAM """
# loop to check the time and adjust brightness accordingly
while True:
    # wait a little
    time.sleep(0.5)
    
    # get the current time in your laptop
    current_brightness = get_crrnt_bgt()

    # check time
    time_now = datetime.datetime.now()
    
    # decreasing screen brightness
    if time_now.hour == 18 and time_now.minute >= 30 and (int(current_brightness) / int(max_value_bgt)) * 100 > 15: # change for 10% if time is 6:30 PM
        subprocess.Popen(["/usr/bin/brightnessctl", "set", "10%"])
    
    elif time_now.hour == 19 and (int(current_brightness) / int(max_value_bgt)) * 100 > 10: # change for 5% if time is 7:00 PM
        subprocess.Popen(["/usr/bin/brightnessctl", "set", "5%"])
        
    elif time_now.hour >= 20 and (int(current_brightness) / int(max_value_bgt)) * 100 > 1: # change for 1% if time is 8:00 PM
        subprocess.Popen(["/usr/bin/brightnessctl", "set", "1"])

    elif time_now.hour < 7 and (int(current_brightness) / int(max_value_bgt)) * 100 > 1: # keep it on 0% until it's 7:00 AM
        subprocess.Popen(["/usr/bin/brightnessctl", "set", "1"])

    else:
        if time_now.hour == 18 and time_now.minute == 29:
            restore_bgt("--init")
        elif time_now.hour == 7:
            restore_bgt("--restore")