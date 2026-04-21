import datetime
import time
import subprocess

""" FUNCTIONS """

def get_flags(current_brightness):
    import sys
    for flag in sys.argv[1:]:
        # if flag is to set something
        if flag[:-( len(flag)-6 )] == "--set=" or flag[:-(len(flag)-3)] == "-s=":
            subprocess.Popen(["brightnessctl", "set", "20%"])
        elif flag == '--restore' or flag == '-r':
            subprocess.Popen(["brightnessctl", "set", f"{current_brightness}%"])


""" MAIN PROGRAM """

get_flags()
#light_process = subprocess.Popen(
#    ["brightnessctl", "set", "10%"]
#)

"""
import datetime
import time
import sys

# variables
current_brightness = ""
value = ""

# detect the current time in your pc / world
time_hour = datetime.datetime.now()
print("this is the current time: {}\nthis is the current minute: {}".format(time_hour.hour, time_hour.minute))

while True:
    # detect the current time in your pc
    time_hour = datetime.datetime.now()

    # wait a little bit
    time.sleep(0.8)

    # get current brightness of the screen
    with open("/sys/class/backlight/intel_backlight/actual_brightness", "r") as actual:
        current_brightness = actual.read()

    # check if HOUR and SCREEN BRIGHTNESS will be changed
    if time_hour.hour >= 20 and time_hour.minute >= 30 and int(current_brightness) >= 1000:
        # open the brightness file and set the value
        with open('/sys/class/backlight/intel_backlight/brightness', 'w') as brightness:
            brightness.write("100")
    
    # passing flags
    for flags in sys.argv[1:]:
        if flags == "-n" or flags == "--normal":
            time.sleep(1.5)
            with open("/sys/class/backlight/intel_backlight/brightness", 'w') as file:
                file.write(current_brightness)
        
        # set a value to restore the brightness
        elif flags.startswith("--set="):
            # get value
            value = flags[6:]
            
            if value == "":
                raise ValueError("mission value after --set")
            with open("/sys/class/backlight/intel_backlight/brightness", 'w') as file:
                file.write(value)
"""