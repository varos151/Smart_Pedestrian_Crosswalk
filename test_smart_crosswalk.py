import unittest
from mock import GPIO
from smart_crosswalk import SmartCrosswalk
from smart_crosswalk_error import SmartCrosswalkError
from unittest.mock import patch, MagicMock, call
from mock import GPIO


class TestSmartCrosswalk(unittest.TestCase):

    def setUp(self):
        self.crosswalk = SmartCrosswalk()

    @patch.object(GPIO,"output")
    def test_set_beacon_on(self, mock_output):
        self.crosswalk.set_beacon(True)
        mock_output.assert_called_once_with(12, GPIO.HIGH)
        self.assertTrue(self.crosswalk.beacon_on)

    @patch.object(GPIO, "input", return_value=GPIO.HIGH)
    def test_pedestrian_detected(self, mock_input):
        self.assertTrue(self.crosswalk.check_pedestrian_presence())
        mock_input.assert_called_once_with(13)

    @patch.object(GPIO, "input", return_value=GPIO.LOW)
    def test_no_pedestrian(self, mock_input):
        self.assertFalse(self.crosswalk.check_pedestrian_presence())

    @patch.object(GPIO, "input", return_value=GPIO.LOW)
    def test_button_pressed(self, mock_input):
        self.assertTrue(self.crosswalk.is_button_pressed())
        mock_input.assert_called_once_with(16)

    @patch.object(GPIO, "input", return_value=GPIO.HIGH)
    def test_button_not_pressed(self, mock_input):
        self.assertFalse(self.crosswalk.is_button_pressed())

if __name__ == "__main__":
    unittest.main()