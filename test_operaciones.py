from operaciones import es_mayor_de_edad

def test_usuario_adulto():
    assert es_mayor_de_edad(25) == True

def test_usuario_menor():
    assert es_mayor_de_edad(15) == False
    