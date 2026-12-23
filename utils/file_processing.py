# Created Thu, 03.12.2026 (@ Pixel 10a)
# (based on 14.11., 24.11. & ??) 

# = Ver. 1 =

# (small fix 20.12.2026 - added 'self.' in line 24)

# Note: Is 'data' a python keyword??

class ProcessCurser():

    def __init__(self, data:str|bytes):

        self.data = data
        self.current_pos = 0


    def process_until(self, marker:str|bytes):

        if type(marker) != type(self.data):
            err = "'marker' must be of same type as '.data' "
            err += f"(expected '{type(self.data)}', got '{type(marker)}')"
            raise TypeError(err)

        m_pos = self.data.find(marker, self.current_pos)

        if m_pos == -1:
            err = f"Can't find '{marker}' at position >= {self.current_pos}."
            raise ValueError(err)
        else:
            content = self.data[ self.current_pos : m_pos ]
            self.current_pos = m_pos + len(marker)  # Not '+='?!
            return content
