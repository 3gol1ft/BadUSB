import time
import usb_hid
from adafruit_hid.keyboard import Keyboard
from keyboard_layout_win_fr import KeyboardLayout
from keycode_win_fr import Keycode

###
# Attention utilisation sur lab obligatoire, et codes adaptés à Linux Debian 13
# clavier : Français
###


art = r"""                                                   
 /$$   /$$           /$$             /$$
| $$  | $$          | $$            | $$
| $$  | $$  /$$$$$$$| $$   /$$  /$$$$$$$
| $$$$$$$$ /$$_____/| $$  /$$/ /$$__  $$
| $$__  $$| $$      | $$$$$$/ | $$  | $$
| $$  | $$| $$      | $$_  $$ | $$  | $$
| $$  | $$|  $$$$$$$| $$ \  $$|  $$$$$$$
|__/  |__/ \_______/|__/  \__/ \_______/
"""

# Script de signature pour le terminal (un peu moche mais bon, c'est pour le fun)
# Conseiller de ne pas utiliser

def ouvreTerminal():
    kbd.send(Keycode.CONTROL, Keycode.ALT, Keycode.T)
    time.sleep(0.8)

def signature():
    layout.write("stty -echo; clear\n")   # coupe l'echo + nettoie l'ecran
    time.sleep(0.2)
    layout.write("cat << 'EOF'\n")
    layout.write(art.strip("\n") + "\n")
    layout.write("EOF\n")
    layout.write("stty echo\n")


def shutdown(): 
    layout.write("systemctl poweroff\n")

#####
## A ne jamais commenter sinon le script ne fonctionne pas
#####

time.sleep(3)
kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayout(kbd)
time.sleep(0.8)  

#####
##Script 0 : Test de signature 
#####

#ouvreTerminal()
#signature()

#####
## SCRIPT 1 : LE SHUTDOWN (attention à reflasher la clé après l'utilisation de ce script => voir github)
##### ( met le sous une fonction)

#ouvreTerminal()
# shutdown()