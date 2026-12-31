# Created Wed, 30.12.2026 (@ Pixel 10a)

# = this file: v0.1.0 =

from db_classes import DataTable
from datetime import datetime

FORMAT_VERSION = "1.1.0"

def write_db_file(file_pth):
    pass


def encode_db_format(title:str, timestamp:datetime|None = None, sep:list|tuple|None = None,
        about:dict, db_content:DataTable):

    encoded = "[*bb-txt-db]\n\n"

    if len(sep) != db_content.count() - 1:
        err = "'sep' param for db encoder must be a list/tuple of strings \
            with <num of seperators> == <num of db_content's columns> - 1."
        raise ValueError(err)

    encoded += "[meta]\n" + _encode_dict(_generate_meta()) + "[/meta]\n\n"
    encoded += "[about]\n" + _encode_dict(about) + "[/about]\n\n"


# Helper functions

def _encode_dict(meta:dict):

    enc = ""
    for attr in meta:
        if not attr:
            err = "Can't encode meta dict with empty attr!"
            raise ValueError(err)
        else:
            enc += f"{attr}={meta[attr]};\n"
    return enc


def _generate_clmn_spec():

    clms = list(db_content.columns)
    c_types = list(db_content.column_types)
    seps_tmp = list(sep)

    row_spec = ""  # v1.1: This is about columns, *not* rows!
    while clms:
        row_spec += "|" + clms.pop(0)
        if c_types:
            row_spec += "{" + c_types.pop(0) + "}
        else:
            row_spec += "{}"
        row_specs += "|"
        if len(seps_temp) > 0:
            row_spec += seps_temp.pop(0) + "|"
        
    return row_spec


def _generate_meta():

    meta = {"title": title}
    meta["timestamp"] = timestamp.isoformat("_")
    meta["format"] = FORMAT_VERSION
    meta["columns"] = _generate_clmn_spec()

    return meta