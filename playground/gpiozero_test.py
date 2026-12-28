#!/usr/bin/python3 -u
# -*- coding: utf-8 -*-
###############################################################################
# gpiozero_test.py                                                            #
# (c) https://github.com/thomaspfeiffer-git/raspberry, 2026                   #
###############################################################################

"""
Test of library python3-gpiozero.
"""


### Packages you might need to install ###
# sudo apt install python3-gpiozero

from gpiozero import LED
import sys
import time

sys.path.append("../libs/")
from Logging import Log
from Shutdown import Shutdown


###############################################################################
# CONFIG ######################################################################
class CONFIG:
    class LED:
        led = "BOARD18"


###############################################################################
# Shutdown stuff ##############################################################
def shutdown_application ():
    """cleanup stuff"""
    Log("Stopping application")
    led.off()
    Log("LED off")
    Log("Application stopped")
    sys.exit(0)


###############################################################################
## main #######################################################################
if __name__ == "__main__":
    shutdown_application = Shutdown(shutdown_func=shutdown_application)

    led = LED(CONFIG.LED.led)
    while True:
        led.on()
        Log("LED on")
        time.sleep(5)
        led.off()
        Log("LED off")
        time.sleep(5)

# eof #

