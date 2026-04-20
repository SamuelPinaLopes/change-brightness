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
    time.sleep(0.4)

    # get current brightness of the screen
    with open("/sys/class/backlight/intel_backlight/actual_brightness", "r") as file:
        current_brightness = file.read()

    # check if is the hour to change the value
    if time_hour.hour >= 0 and int(current_brightness) >= 1000:
        
        # open the brightness setting file
        with open('/sys/class/backlight/intel_backlight/brightness', 'r+') as brightness:
            
            # get current brightness of screen
            value = brightness.read()

            # if value isn't correct, change it down
            if int(value) > 2000 and len(value) > 0:
                print('change it down to 0')
                brightness.write("100")    

    # passing flags
    for flags in sys.argv[1:]:
        if flags == "-n" or flags == "--normal":
            print(flags)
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
                
    break


