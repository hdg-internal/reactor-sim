from reactor import Reactor

def run_simulation():
    reactor = Reactor(temperature=300, pressure=5)

    for step in range(10):
        reactor.update(5)
        print(f"Step {step}: {reactor.status()}")

if __name__ == "__main__":
    run_simulation()