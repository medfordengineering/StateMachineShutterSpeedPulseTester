from rp2 import PIO, StateMachine, asm_pio
from machine import Pin
import time

class PulseWidth:
    counter=0
    @asm_pio()
    def pulse_capture():
        wrap_target()
        mov(x, invert(null)) #move the full monty-32bits to the x register
        wait(1, pin, 0)      #wait for shutter sensor to see light
        label("timer")
        jmp(x_dec, "test")   #subtract one from x register
        jmp ("timerstop")    #fail safe if shutter sensor remains on
        label("test")
        jmp(pin, "timer")    #check if shutter sensor is still sees light
        label("timerstop")      
        mov(isr, invert(x))      
        push()    
        wrap()
        
    def __init__(self,pulsePin):
        self.sm = StateMachine(PulseWidth.counter,PulseWidth.pulse_capture,freq=1_000_000, in_base=pulsePin, jmp_pin=pulsePin)
        self.sm.active(1)
        PulseWidth.counter += 1
        
    def pulse_width(self):
        return self.sm.get() *2
        
sensor1=PulseWidth(13)
sensor2=PulseWidth(12)

while True:
    print("ready")

    width = sensor1.pulse_width()
    print("PulseWidth1:", width)
    
    width = sensor2.pulse_width()
    print("PulseWidth2:", width)
   
    time.sleep(.5)
    