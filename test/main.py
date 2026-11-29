from machine import Pin
from utime import sleep

class Gate:
    def __init__(self, a: int | Pin, b: int | Pin, y: int | Pin) -> None:
        self._a = Pin(a, Pin.OUT, value=False)
        self._b = Pin(b, Pin.OUT, value=False)
        self._y = Pin(y, Pin.IN)

    def a(self, value: bool | None = None) -> bool:
        if value is not None:
            self._a.value(value)
            return value
        return self._a.value() != 0

    def b(self, value: bool | None = None) -> bool:
            if value is not None:
                self._b.value(value)
                return value
            return self._b.value() != 0

    def y(self) -> bool:
        return self._y.value() != 0

gates = [Gate(2, 3, 4), Gate(5, 6, 7), Gate(12, 11, 13), Gate(9, 8, 10)]
value = 0

def main(delay: int = 250) -> None:
    global value
    try:
        while True:
            value = (value + 1) & 0xff
            gates[0].a((value >> 7) & 1 != 0)
            gates[0].b((value >> 6) & 1 != 0)
            gates[1].a((value >> 5) & 1 != 0)
            gates[1].b((value >> 4) & 1 != 0)
            gates[2].a((value >> 3) & 1 != 0)
            gates[2].b((value >> 2) & 1 != 0)
            gates[3].a((value >> 1) & 1 != 0)
            gates[3].b((value >> 0) & 1 != 0)
            sleep(delay / 1000.0)
            output = sum([(1 << index) if gate.y() else 0 for (index, gate) in enumerate(gates)])
            print(f"input:  {bin(value)[2:]:>08}")
            print(f"output: {bin(output)[2:]:>04}")
    except KeyboardInterrupt:
        pass

if __name__ == '__main__':
    # Wait for USB to be ready
    sleep(0.1)
    main()
