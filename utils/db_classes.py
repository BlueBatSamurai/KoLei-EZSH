# Created Mon, 21.12.2026 (@ Pixel 10a)
# (based on 02.-14.11.)

# = this file: v0.2.0 =

# 22.12.: changed file name 
# ("db_methods" -> "db_classes.py")

class _DataTableBase():  # abstract base class

    def select(self, *columns):
        collumn_indices = []
        new_columns = []
        new_data = []  # not 'set()'!
        for x in columns:
            if not x in self.columns:
                err = f"{x} is not a valid column name."
                raise KeyError(err)
            #elif x in new_columns: # -> Also for excerpt tables, no double appearence of a column name!
            #    err = f"Column name {x} cannot appear twice."
            #    raise ValueError(err)
            # ^This error may be removed...
            else:
                new_collumns.append(x)
                x_index = self.columns.index(x)
                collumn_indices.append(x_index)
        for row in self.data:
            row_cut = []
            for i in collumn_indices:
                row_cut.append(row[i])
            new_data.append(row_cut)
        return DataTableExported(new_columns, new_data)

    def select_where(self, column:str, value):
        pass

    # 23.12. [v0.1.0]: changed name (not 'select_distinct()'?)
    def distinct(self, *columns):  # Or just one 'column'?
        pass

    def select_ord_by(self, **columns):
        pass

    def count(self):
        return len(self.data)


    def _check_row_types(self, row:list|tuple):
        error = None
        for i in range(len(row)):
            attr_value = row[i]
            correct_type = self.column_types[i]
            has_type = str(type(attr_value))
        if attr_value == None or correct_type == None:
            continue
        if has_type != correct_type:
            error = f"(Expected: {correct_type}, got: {has_type})"
        return error


class DataTable( _DataTableBase ):

    def __init__( self, columns:list|tuple, column_types:list|tuple|None = None, 
            primary_keys:list|tuple|None = None, data:set = set() ):
        self.columns = ()
        for x in columns:
            x = str(x).lower()
            if not x in self.columns:
                self.columns += (x,)
            else:  # Added this check here, where it's actually needed...
                err = f"Column name {x} cannot appear twice."
                raise ValueError(err)
        # Added 31.12.26 [v0.2.0]
        self.col_num = len(self.columns)
        if column_types == None:
            self.column_types = (None,) * self.col_num
        elif len(column_types) == self.col_num:
            self.column_types = column_types
        else:
            err = "'column_types', if specified, must be a list/tuple of the same length as 'columns'."
            raise ValueError(err)

        for row in data:
            if type(row) not in (list, tuple): 
                err = f"'data' must be a set of lists and/or tuples. (Invalid: {type(row)})"
                raise TypeError(err)
            elif len(row) != self.col_num:
                err = "All entries of 'data' must be of the same lenght as 'columns'. "
                err += f"(Invalid row: {row})"
                raise ValueError(err)
            row_type_error = self._check_row_types(row)
            if row_type_error != None:
                err = "Each entry of a row in 'data' must have the type defined in 'column_types'. "
                err += row_type_error
                raise TypeError(err)
        self.data = data

        # new:
        for x in primary_keys:
            if x not in self.columns:
                err = f"{x} is not a valid column name."  # copied from '.select()'
                raise KeyError(err)
        #if self.select(primary_keys).count() != self.select_distinct(primary_keys).count():
        #    err = 
        pass


    def insert(self, columns:list|tuple, values:list|tuple):
        pass
    
    def update(self, column:str, value):
        pass


class DataTableExported( _DataTableBase ):
    
    def __init__(self, columns:list|tuple, data:list|tuple = ()):
        self.columns = tuple(columns)
        self.data = tuple(data)
