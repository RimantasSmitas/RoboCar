#PWM test
import RPi.GPIO as GPIO
from time import sleep

IN1 = 4
IN2 = 17


GPIO.cleanup()
GPIO.setwarnings(False)			#disable warnings
GPIO.setmode(GPIO.BCM)	#set pin numbering system
GPIO.setup(IN1,GPIO.OUT)
GPIO.setup(IN2,GPIO.OUT)

pi_pwm = GPIO.PWM(IN1,1000)		#create PWM instance with frequency
pi_pwm.start(0)
pi_pwm1 = GPIO.PWM(IN2,1000)		#create PWM instance with frequency
pi_pwm1.start(0)


#start PWM of required Duty Cycle 
while True:
    pi_pwm1.ChangeDutyCycle(100)
    for duty in range(0,101,1):
        pi_pwm.ChangeDutyCycle(duty) #provide duty cycle in the range 0-100
        sleep(0.1)
    for duty in range(100,0,-1):
        pi_pwm.ChangeDutyCycle(duty)
        sleep(0.1)
    pi_pwm.ChangeDutyCycle(100)
    for duty in range(0,101,1):
            pi_pwm1.ChangeDutyCycle(duty) #provide duty cycle in the range 0-100
            sleep(0.1)
    for duty in range(100,0,-1):
            pi_pwm1.ChangeDutyCycle(duty)
            sleep(0.1)