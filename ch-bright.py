import datetime
import time
import subprocess

""" VARIABLES """
cont = 0

""" FUNCTIONS """

def get_flags(current_brightness):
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

get_flags(open('/sys/class/backlight/intel_backlight/actual_brightness', 'r').read())

while True:
    # wait a little
    time.sleep(0.6)
    # check time
    time_now = datetime.datetime.now()
    # testing
    print(time_now.hour)
    print(time_now.minute)
    print("\n\n")
    
    if cont == 3:
        break
    else:
        cont+=1