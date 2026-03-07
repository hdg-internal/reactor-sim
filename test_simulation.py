from src.reactor import Reactor

def test_temperature_update():
    reactor = Reactor(300, 5)
    reactor.update(10)

    assert reactor.temperature == 310
    