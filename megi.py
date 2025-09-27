import time
import random
from datetime import datetime, timedelta

def get_bangladesh_time():
    return datetime.utcnow() + timedelta(hours=6)

possible_numbers = [1, 2, 5, 8, 10, 15, 20, 30, 40]

RED = '\u001B[91m'  # Termux-compatible red color code
RESET = '\u001B[0m'

signals_24h = []

def generate_signal():
    return random.choice(possible_numbers)

def add_signal():
    now = get_bangladesh_time()
    signal_time = now + timedelta(seconds=10)  # Signal shows 10 seconds ahead
    signal_number = generate_signal()
    signals_24h.append((signal_time, signal_number))
    cutoff = now - timedelta(hours=24)
    while signals_24h and signals_24h[0][0] < cutoff:
        signals_24h.pop(0)

def display_signals():
    now = get_bangladesh_time()
    print(f"Bangladesh Time: {now.strftime('%Y-%m-%d %H:%M:%S')}")
    print("1xBet Mega Wheel Signals (Will appear after 10 seconds):")
    print("-" * 40)
    for s_time, number in signals_24h:
        if s_time > now:
            print(f"Time: {s_time.strftime('%H:%M:%S')} | Possible Number: {RED}{number}{RESET}")
    print("-" * 40)

def main():
    print("Mega Wheel Signal Script running with Bangladesh Time...")
    try:
        while len(signals_24h) < 100:  # Generate 100 signals
            add_signal()
            display_signals()
            time.sleep(10)
            print("
" * 2)
        print("Completed 100 signals.")
    except KeyboardInterrupt:
        print("Script stopped by user.")

if __name__ == "__main__":
    main()