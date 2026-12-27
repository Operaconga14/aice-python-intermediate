def num_convert():
    try:
        val = input("Write out a number: ")
        print( int(val))
    except ValueError as e:
        raise ValueError(e)
    else:
        return type(val)
    finally:
        pass


num_convert()