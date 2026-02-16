class Television:
    min_volume = 0
    max_volume = 100
    min_channel = 1
    max_channel = 999

    def __init__(self):
        self.is_on = False
        self.volume = 10
        self.channel = 1

    def television_ison(self):
        self.is_on = True

    def television_isoff(self):
        self.is_on = False
        return self.is_on

    def increase_volume(self):

        if not self.is_on:
            raise ValueError("TV is off")
        if self.volume < Television.max_volume:
            self.volume += 1

    def decrease_volume(self):

        if not self.is_on:
            raise ValueError("TV is off")
        if self.volume > Television.min_volume:
            self.volume -= 1

    def increase_channel(self):
        if not self.is_on:
            raise ValueError("TV is off")
        if self.channel < Television.min_channel:
            self.channel += 1

    def decrease_channel(self):
        if not self.is_on:
            raise ValueError("TV is off")
        if self.channel > Television.max_channel:
            self.channel -= 1

    # def volume(self):
    #
    #     return self.volume
    #
    # def channel(self):
    #
    # return self.channel
