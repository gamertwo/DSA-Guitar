
"""
GuitarString.py

Simulates a vibrating guitar string using the Karplus-Strong
algorithm.

Students must select and implement a suitable data structure
(e.g., Queue, Deque, or Stack-based Queue) to store and process
the audio samples.

The selected data structure must support the FIFO sample-processing
behavior required by the Karplus-Strong algorithm.

Students must complete the methods marked for implementation
while maintaining compatibility with the supplied
GuitarHeroLite.py client program.
"""

import random


class GuitarString:
    def __init__(self, frequency):
        self.N = round(44100 / frequency)

        # Initialize your selected data structure
        self.buffer = None

        self.last_sample = 0.0

        for i in range(self.N):
            # Student implementation
            pass

    def pluck(self):
        # Student implementation
        pass

    def tic(self):
        # Student implementation
        pass

    def sample(self):
        # Student implementation
        pass
