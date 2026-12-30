# Created Wed, 23.12.2026 (@ PC)
# (based on 11.-14.11.)

# = this file: v1.0.1 =
# (BB-TXT-DB format v1.0.0)

from file_processing import ProcessCursor
from db_classes import DataTable


#CRITICAL_CHARS = r"\;="  # All of these characters must/should be escaped with a backslash. (Also backslash itself.)

SUPPORTED_DATA_TYPES = {
    "str": str,
    "int": int,
    "float": float,
    "bool": bool,
    "": None       
    # --> "columns=foo{}|..." with empty brackets means 'unspecified type'. (Don't use something like "null".)
}
# Somehow add further specification for 'int' or 'float'? (e.g. "int+" -> only positive integers??)


# Decoder function
def read_db_file(file_pth):

    with open(file_pth, "r", enc = "utf-8") as db_file:

        # Remove all whitespace before doig anything else... 
        # -> Is there a string method for this?! Otherwise, do it like:

        nonlocal file_cleaned = ""
        for c in db_file.read():
            if not c.isspace():
                file_cleaned += c
    
    # Start processing data
    content = ProcessCurser(file_cleaned)    
    content.process_until("[*bb-txt-db]")

    content.process_until("[meta]")
    meta_raw = content.process_until("[/meta]")
    meta = _decode_meta(meta_raw)

    content.process_until("[about]")
    about_raw = content.process_until("[/about]")
    about = _decode_meta(about_raw)

    content.process_until("[data]")
    data_raw = content.process_until("[/data]")
    db_content = _decode_data(data_raw, meta[columns])

    # Return: tuple (dict, dict, DataTable)
    return (meta, about, db_content)


# Helper functions

def _split_by_semicolons(stuff:str):

    split = stuff.split(";")

    # Handling escaped semicolons [\;]
    i = 0
    while i < len(split):
        if split[i].endswith("\\"):
            split = split[:i] + [split[i] + ";" + split[i+1]] + split[i+2:]
        # Sollte so funktionieren, wenn ich keinen Denkfehler hatte...
        i += 1

    return split


def _decode_meta(encoded:str):

    split = _split_by_semicolons(encoded)

    meta = {}
    for entry in split:
        if entry == "":
            continue
        data = entry.partition("=")
        if "" in data[:2]:
            err = f"Meta entry '{entry}' is invalid. (Expected scheme: 'key=value;' - only <value> may be empty.)"
            raise ValueError(err)
        else:
            meta[ data[0] ] = data[2]

    return meta


def _decode_data(encoded:str, column_spec:str):

    entries_raw = _split_by_semicolons(encoded)
    columns_raw = column_spec.split("|")  # 'column_spec' => attribute "columns" from [meta].

    columns = {}
    for x in columns_raw[::2]:
        if not ("{" in x or "}" in x):  # Make '{}' optional??
            c_name = x
            c_type = ""
        else:  
            c_name = content.process_until("{")
            c_type = content.process_until("}")
        try:
            columns[c_name] = SUPPORTED_DATA_TYPES[c_type]
        except KeyError:
            err = f"'{c_type}' is not a supported data type."
            raise ValueError(err)
    
    seperators = columns_raw[1::2]  # Every 2nd arg: "columns=...|x|...|y|..." -> ("x","y")
    
    if len(seperators) != len(columns) -1:
        err = "'columns' in [meta] section must follow scheme \
            '<c1>{<t1>}|<sep1>|<c2>{<t2>}|<sep2>|...' \
            with <number of seperators> == <number of column names> -1."
        raise ValueError(err)
    
    data = set()

    for entry in entries_raw:

        row = []
        content = ProcessCurser(entry)
        for sep in seperators:
            row.append( content.process_until(sep) )
        row.append( content.get_leftover() )

        if row in data:
            err = f"Data row '{row}' appears multiple times in file!"
            raise ValueError(err)
        else:
            data.add(row)

    return DataTable( columns.keys(), columns.values(), data=data)
