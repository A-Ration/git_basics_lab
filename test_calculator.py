import calculator
def test_add () :
    assert calculator . add (2 , 3) == 5
    assert calculator . add ( -1 , 1) == 0
def test_subtract () :
    assert calculator . subtract (10 , 4) == 6
def test_multiply () :
    assert calculator . multiply (3 , 7) == 21
def test_divide () :
    assert calculator . divide (10 , 2) == 5.0
    try :
        calculator . divide (1 , 0)
    except ValueError :
        assert False , " Expected ValueError "