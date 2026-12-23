# Created Thu, 03.12.2026 (@ Pixel 10a)
# (based on 14.11., 24.11. & ??) 

# = this file: v1.1.0 =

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
            # Modified (v1.1)
            data_shortened = self.data[:10] + "..." if len(self.data) > 13  else self.data  # ??
            err = f"(ProcessCurser) Can't find '{marker}' in {data_shortened} at position >= {self.current_pos}."
            raise ValueError(err)
        else:
            content = self.data[ self.current_pos : m_pos ]
            self.current_pos = m_pos + len(marker)  # Not '+='?!
            return content

    # [v1.1] Added 23.12.2026 (for db decoder):
    def get_leftover(self):  # ~'process_till_end()'~ 
        content_left = self.data[ self.current_pos :]
        # self.current_pos = len(self.data) ??
        return content_left
