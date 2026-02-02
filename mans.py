def to_celsius(f):
    pass

def test(f):
    c = round((f - 32) * 5 / 9)
    print(f, "градусов по Фаренгейту - это", c, "градусов по Цельсию")

test(100)
test(88)
test(104)
test(112)