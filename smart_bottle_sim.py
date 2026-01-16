import time
import random

# Simulated bottle states
bottle_open = False
temperature = 25  # in Celsius

# Simulated recognized users
user_profiles = {
    "Alice": {"preferred_temp": 40},
    "Bob": {"preferred_temp": 15}
}

def simulate_servo(action):
    global bottle_open
    if action == "open":
        if not bottle_open:
            print("🟢 Bottle cap is opening...")
            bottle_open = True
        else:
            print("⚠️ Bottle is already open.")
    elif action == "close":
        if bottle_open:
            print("🔴 Bottle cap is closing...")
            bottle_open = False
        else:
            print("⚠️ Bottle is already closed.")

def heat_water(target_temp):
    global temperature
    print(f"🔥 Heating water to {target_temp}°C...")
    while temperature < target_temp:
        temperature += 1
        print(f"Temperature: {temperature}°C")
        time.sleep(0.1)
    print("✅ Water heated successfully.")

def cool_water(target_temp):
    global temperature
    print(f"❄️ Cooling water to {target_temp}°C...")
    while temperature > target_temp:
        temperature -= 1
        print(f"Temperature: {temperature}°C")
        time.sleep(0.1)
    print("✅ Water cooled successfully.")

def process_command(command, user):
    command = command.lower()

    if "open" in command:
        simulate_servo("open")
    elif "close" in command:
        simulate_servo("close")
    elif "heat" in command:
        temp = user_profiles[user]["preferred_temp"]
        heat_water(temp)
    elif "cool" in command:
        temp = user_profiles[user]["preferred_temp"]
        cool_water(temp)
    elif "status" in command:
        print(f"📦 Bottle is {'open' if bottle_open else 'closed'}, temperature: {temperature}°C")
    else:
        print("🤖 I didn't understand that command.")

def smart_bottle():
    print("🔊 Welcome to AI Smart Bottle Prototype")
    user = input("Please enter your name: ")

    if user not in user_profiles:
        print("👤 New user detected. Creating default preferences...")
        user_profiles[user] = {"preferred_temp": 30}

    print(f"Hello, {user}! How can I help you with your smart bottle?")
    print("Commands: open, close, heat, cool, status, quit")

    while True:
        command = input("🗣️ Your command: ")
        if command.lower() == "quit":
            print("👋 Goodbye!")
            break
        process_command(command, user)

# Run the simulation
smart_bottle()
