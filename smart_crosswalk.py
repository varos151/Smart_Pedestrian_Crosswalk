import time
try:
    import RPi.GPIO as GPIO
except (ImportError, RuntimeError):
    from mock import GPIO

from smart_crosswalk_error import SmartCrosswalkError


class SmartCrosswalk:
    """
    Smart Pedestrian Crosswalk Controller.
    - Sensor 1: HC-SR501 PIR Motion Sensor on Pin 13 (BOARD mode).
    - Sensor 2: Manual Pushbutton on Pin 16 (BOARD mode, PUD_UP).
    - Actuator: Warning LED Beacon on Pin 12 (BOARD mode) with 270/330 Ohm series resistor.
    """

    PIR_PIN = 13
    LED_PIN = 12
    BUTTON_PIN = 16
    MANUAL_DURATION = 10.0

    def __init__(self):
        GPIO.setmode(GPIO.BOARD)
        GPIO.setwarnings(False)
        GPIO.setup(self.PIR_PIN, GPIO.IN)
        GPIO.setup(self.BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
        GPIO.setup(self.LED_PIN, GPIO.OUT)

        self.beacon_on = False
        GPIO.output(self.LED_PIN, GPIO.LOW)

    def set_beacon(self, state: bool) -> None:
        """
        User Story 1: Turns the warning LED on Pin 12 ON or OFF and updates self.beacon_on.
        Raises SmartCrosswalkError if state is not a boolean.
        """
        if not isinstance(state, bool):  # FIXED: the docstring requires this check
            raise SmartCrosswalkError(f"Beacon state must be a bool, got {state!r}")
        if state == True:
            GPIO.output(self.LED_PIN, GPIO.HIGH)
        else:
            GPIO.output(self.LED_PIN, GPIO.LOW)
        self.beacon_on = state
        pass

    def check_pedestrian_presence(self) -> bool:
        """
        User Story 2: Checks whether a pedestrian is detected by the PIR sensor on Pin 13.
        Returns True if GPIO.HIGH (1), False if GPIO.LOW (0).
        Raises SmartCrosswalkError on invalid pin readings.
        """
        reading = GPIO.input(self.PIR_PIN)
        if reading == GPIO.HIGH:
            return True
        if reading == GPIO.LOW:
            return False
        raise SmartCrosswalkError(f"Invalid PIR reading on pin {self.PIR_PIN}: {reading!r}")
        pass

    def is_button_pressed(self) -> bool:
        """
        User Story 3: Checks whether the manual button on Pin 16 is pressed (GPIO.LOW).
        Raises SmartCrosswalkError on invalid pin readings.
        """
        reading = GPIO.input(self.BUTTON_PIN)
        if reading == GPIO.LOW:
            return True
        if reading == GPIO.HIGH:
            return False
        raise SmartCrosswalkError(f"Invalid button reading on pin {self.BUTTON_PIN}: {reading!r}")
        pass

    def activate_manual_beacon(self) -> None:
        """
        User Story 3: If the manual button is pressed, turns the LED ON for 10 seconds
        without checking the PIR sensor, then turns it OFF.
        """
        if not self.is_button_pressed():
            return
        self.set_beacon(True)
        try:
            time.sleep(self.MANUAL_DURATION)
        finally:
            self.set_beacon(False)
        pass

    def manage_crosswalk(self) -> None:
        """
        User Story 4: Polls the manual button and updates the LED based on PIR presence.
        """
        if self.is_button_pressed():
            self.activate_manual_beacon()
        else:
            self.set_beacon(self.check_pedestrian_presence())
        pass

    def cleanup(self) -> None:
        GPIO.output(self.LED_PIN, GPIO.LOW)
        self.beacon_on = False
        GPIO.cleanup()
