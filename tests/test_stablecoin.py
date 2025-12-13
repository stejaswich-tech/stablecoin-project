from stablecoin.core import StableCoin

def test_mint():
    coin = StableCoin()
    coin.mint("pavan", 100)
    assert coin.get_balance("pavan") == 100

def test_burn():
    coin = StableCoin()
    coin.mint("pavan", 100)
    coin.burn("pavan", 50)
    assert coin.get_balance("pavan") == 50

def test_transfer():
    coin = StableCoin()
    coin.mint("pavan", 100)
    coin.transfer("pavan", "teja", 30)
    assert coin.get_balance("pavan") == 70
    assert coin.get_balance("teja") == 30

def test_total_supply():
    coin = StableCoin()
    coin.mint("pavan", 100)
    coin.mint("teja", 50)
    assert coin.get_total_supply() == 150
