import unittest

from src.television.television import Television


class TestTelevision(unittest.TestCase):

    def test_initial_power_state(self):
        tv = Television()
        self.assertFalse(tv.television_ison())

    def test_that_television_is_turn_on(self):
        tv = Television()
        tv.television_ison()
        self.assertTrue(tv.is_on)

    def test_that_television_is_turn_off(self):
        tv = Television()
        tv.television_isoff()
        self.assertFalse(tv.is_on)

    def test_that_i_can_not_increase_volume_when_television_isoff(self):
        tv = Television()
        tv.television_isoff()
        with self.assertRaises(ValueError):
            tv.increase_volume()

    def test_that_i_can_not_decrease_volume_when_television_isoff(self):
        tv = Television()
        tv.television_isoff()
        with self.assertRaises(ValueError):
            tv.decrease_volume()

    def test_that_i_can_increase_volume_when_television_ison(self):
        tv = Television()
        tv.television_ison()
        self.assertTrue(tv.increase_volume)

    def test_that_i_can_decrease_volume_when_television_ison(self):
        tv = Television()
        tv.television_ison()
        self.assertTrue(tv.decrease_volume)

    def test_that_i_cannot_increase_channel_when_television_isoff(self):
        tv = Television()
        tv.television_isoff()
        with self.assertRaises(ValueError):
            tv.increase_channel()

    def test_that_i_cannot_decrease_channel_when_television_isoff(self):
        tv = Television()
        tv.television_isoff()
        with self.assertRaises(ValueError):
            tv.decrease_channel()

    def test_that_i_increase_channel_when_television_ison(self):
        tv = Television()
        tv.television_ison()
        self.assertTrue(tv.increase_channel)

    def test_that_i_increase_channel_multiple_times_when_television_ison(self):
        tv = Television()
        tv.television_ison()
        tv.increase_channel()
        tv.increase_channel()
        self.assertTrue(tv.increase_channel)

    def test_that_i_decrease_channel_multiple_times_when_television_ison(self):
        tv = Television()
        tv.television_ison()
        tv.decrease_channel()
        tv.decrease_channel()
        self.assertTrue(tv.increase_channel)

    def test_that_i_can_decrease_and_increase_channel_at_thesame_time_when_television_ison(self):
        tv = Television()
        tv.television_ison()
        tv.decrease_channel()
        tv.increase_channel()
        tv.decrease_channel()
        self.assertTrue(tv.increase_channel)



