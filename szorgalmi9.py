print('Diszkrét modellek és alkalmazásai - Ciklikus kódok - szorgalmi feladatok')

# A math és a sympy használható, kivéve a sympy.crypto modult és a feladatnál
# külön tiltott függvényeket. A fájl futtatása minden feladatra kiírja, hogy
# OK, not implemented vagy FAILED, az utóbbinál azt is, mit vártunk és mi jött ki.


# 1. feladat -----------------------------------------------------------------
# A jegyzet szerint a CRC maradékát a gép léptetőregiszterrel számolja, a
# g(x) eltoltjait XOR-olja az üzenethez. Írd meg ugyanezt egész számokon,
# lista nélkül. Az msg az üzenet u(x) polinomja, a g a generátorpolinom,
# mindkettő egész szám, a bitjei az együtthatók. Add vissza ugyanilyen
# számként az u(x)·x^(deg(g)) mod g(x) maradékot. Az a << i az a bitjeit i
# hellyel balra tolja, az a ^ b a bitenkénti XOR, az a.bit_length() a szám
# bitjeinek száma.
# Nem használható: sympy.
def crc_remainder(msg, g):
    n = g.bit_length() - 1
    remainder = msg << n

    while remainder.bit_length() - 1 >= n:
        shift = remainder.bit_length() - g.bit_length()
        remainder ^= g << shift

    return remainder


# Do not modify this part!
def test_crc_remainder():
    assert crc_remainder(0b1101, 0b1011) == 1, f'crc_remainder(0b1101, 0b1011): várt 1, kapott {crc_remainder(0b1101, 0b1011)!r}'
    assert crc_remainder(0b1, 0b1011) == 3, f'crc_remainder(0b1, 0b1011): várt 3, kapott {crc_remainder(0b1, 0b1011)!r}'
    assert crc_remainder(0b1011, 0b1011) == 0, f'crc_remainder(0b1011, 0b1011): várt 0, kapott {crc_remainder(0b1011, 0b1011)!r}'
    assert crc_remainder(0, 0b1011) == 0, f'crc_remainder(0, 0b1011): várt 0, kapott {crc_remainder(0, 0b1011)!r}'
    assert crc_remainder(0b1, 0b11) == 1, f'crc_remainder(0b1, 0b11): várt 1, kapott {crc_remainder(0b1, 0b11)!r}'
    assert crc_remainder(0b111, 0b11) == 1, f'crc_remainder(0b111, 0b11): várt 1, kapott {crc_remainder(0b111, 0b11)!r}'
    assert crc_remainder(0b110, 0b11) == 0, f'crc_remainder(0b110, 0b11): várt 0, kapott {crc_remainder(0b110, 0b11)!r}'

if __name__ == '__main__':
    tests = [test_crc_remainder]
    for test in tests:
        name = test.__name__[5:]
        try:
            test()
            print(f'{name:28} OK')
        except NotImplementedError:
            print(f'{name:28} not implemented')
        except AssertionError as e:
            print(f'{name:28} FAILED: {e}')
