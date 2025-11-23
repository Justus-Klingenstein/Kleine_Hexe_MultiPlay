import time
from pythonosc import udp_client
import datetime

def parse_time_input(text):
    text = text.strip()
    parts = text.split(":")

    if len(parts) == 1:
        hour = int(parts[0])
        minute = 0
        second = 0
    elif len(parts) == 2:
        hour = int(parts[0])
        minute = int(parts[1])
        second = 0
    elif len(parts) == 3:
        hour = int(parts[0])
        minute = int(parts[1])
        second = int(parts[2])
    else:
        raise ValueError("Ungültiges Zeitformat.")

    return datetime.time(hour=hour, minute=minute, second=second)

def time_to_datetime(t):
    now = datetime.datetime.now()
    return now.replace(hour=t.hour, minute=t.minute, second=t.second, microsecond=0)

def wait_until(dt_target, osc_address, client):
    print(f"Warte bis {dt_target.time()} ...")
    while True:
        if datetime.datetime.now() >= dt_target:
            print(" → Sende OSC:", osc_address)
            client.send_message(osc_address, None)
            break
        time.sleep(0.2)

# --- KONFIG ---
MP_IP = "127.0.0.1"
MP_PORT = 32
OSC_ADDRESS = "/cue/G/go"   # PASST du an deinen Cue-Namen an!

client = udp_client.SimpleUDPClient(MP_IP, MP_PORT)

# HALBZEIT AUSWAHL
print("Welche Hälfte?\n1 = Erste Halbzeit (3 Gong-Signale)\n2 = Zweite Halbzeit (1 Gong)")
wahl = input("> ").strip()

if wahl not in ("1", "2"):
    print("Ungültige Auswahl.")
    exit()

# --- ERSTE HALBZEIT ---
if wahl == "1":
    print("Startzeit der 1. Halbzeit eingeben (z.B. 15:30:00 oder 15:30 oder 15)")
    t_start = parse_time_input(input("> "))

    dt_start = time_to_datetime(t_start)

    # Zeiten berechnen
    dt_minus_15 = dt_start - datetime.timedelta(minutes=15)
    dt_minus_5 = dt_start - datetime.timedelta(minutes=5)

    print("\nGeplante Gongs:")
    print(" -15 Minuten:", dt_minus_15.time())
    print("  -5 Minuten:", dt_minus_5.time())
    print("   Startzeit:", dt_start.time(), "\n")

    # Ausführen
    wait_until(dt_minus_15, OSC_ADDRESS, client)
    wait_until(dt_minus_5, OSC_ADDRESS, client)
    wait_until(dt_start, OSC_ADDRESS, client)

    print("\nALLE Gongs der ersten Halbzeit wurden ausgeführt.")

# --- ZWEITE HALBZEIT ---
else:
    print("Gib die Zeit für den Gong zur 2. Halbzeit ein:")
    t_half = parse_time_input(input("> "))
    dt_half = time_to_datetime(t_half)

    print("\nGeplanter Gong:", dt_half.time(), "\n")

    wait_until(dt_half, OSC_ADDRESS, client)

    print("\nGong für die zweite Halbzeit wurde ausgeführt.")
