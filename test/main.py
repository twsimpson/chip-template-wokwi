from machine import Pin
from utime import sleep

LED = Pin('LED', Pin.OUT, value=False)

def main(delay: int = 250) -> None:
    try:
        while True:
            LED.toggle()
            sleep(delay / 1000.0)
    except KeyboardInterrupt:
        pass

if __name__ == '__main__':
    # Wait for USB to be ready
    sleep(0.1)
    main()
