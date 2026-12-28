# Created Thu, 03.12.2026 (@ Pixel 10a)
# (based on 14.11., 24.11. & ??) 

# = this file: v1.2.0 =

# (small fix 20.12.2026 - added 'self.' in line 24)

# ~Note: Is 'data' a python keyword??~

# [v1.2] 28.12.2026: Changed class name. ("Curser" -> "Cursor"!)

class ProcessCursor():

    def __init__(self, data:str|bytes):

        self.data = data
        self.current_pos = 0


    def process_until(self, marker:str|bytes):

        if type(marker) != type(self.data):
            err = "(ProcessCursor) 'marker' must be of same type as '.data' "
            err += f"(expected '{type(self.data)}', got '{type(marker)}')"
            raise TypeError(err)

        m_pos = self.data.find(marker, self.current_pos)

        if m_pos == -1:
            # Modified (v1.1)
            cutoff = 15
            data_shortened = self.data[:cutoff-3] + "..." if len(self.data) > cutoff else self.data  # ??
            err = f"(ProcessCursor) Can't find '{marker}' in {data_shortened} at position >= {self.current_pos}."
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
