import pyautogui, time, mss
fishing_time = 0
# --- CONFIGURATION ---
pyautogui.PAUSE = 0
pyautogui.FAILSAFE = True

# PyAutoGUI Coordinates (from your calibrator)
button_x, button_y = 832, 667
max_fish_x, max_fish_y = 711, 815
max_depth_x, max_depth_y = 850, 823

# --- DYNAMIC SCALING FIX ---
with mss.MSS() as sct:
    # XPS 17 Scaling Ratio (Physical width / Scaled width)
    SCALE = sct.monitors[0]['width'] / pyautogui.size().width


def get_physical_mon(x, y):
    """Converts GUI (x,y) to Physical (top,left) for MSS"""
    return {"top": int(y * SCALE), "left": int(x * SCALE), "width": 1, "height": 1}


def solid_click(x, y):
    """Reliable click for Tiny Fishing"""
    pyautogui.moveTo(x, y)
    time.sleep(0.14)
    pyautogui.mouseDown()
    time.sleep(0.1)
    pyautogui.mouseUp()
    time.sleep(0.1)


def check_popup(sc):
    # Popup detection at scaled (1000, 690)
    mon = get_physical_mon(1000, 690)
    target_col = (249, 217, 77)
    im = sc.grab(mon)
    if im.pixel(0, 0)[:3] == target_col:
        time.sleep(0.5)
        # Grid click sequence
        for cx, cy in [(1000, 690), (850, 690), (750, 690), (800, 690)]:
            solid_click(cx, cy)
        time.sleep(2)
        solid_click(850, 850)

def check_chest():
    pyautogui.pixelMatchesColor(850, 850, (33, 33, 51))
    solid_click(850, 850)
    time.sleep(0.2)


# --- MAIN EXECUTION ---
print(f"XPS Scaling Detected: {SCALE * 100}%")
time.sleep(3)
fish_move = 1050
check_chest()



with mss.MSS() as sct:
    # Main fishhook check
    hook_monitor = get_physical_mon(810, 710)
    target_bgr = (240, 69, 197)

    while True:
        fishing_time = 0
        check_popup(sct)
        time.sleep(0.2)

        while not pyautogui.pixelMatchesColor(916, 662, (159, 200, 254), tolerance=25):
            time.sleep(0.01)

        time.sleep(0.4)
        solid_click(button_x, button_y)
        time.sleep(0.5)

        # Catching mode
        pyautogui.moveTo(button_x, button_y + 110)
        time.sleep(0.2)

        # Catching mode
        pyautogui.mouseDown()
        last_move = 0  # Track the last position to avoid redundant moves

        while True:
            # A tiny delay is still needed so the Browser can actually DRAW the fish
            # 0.0005 is essentially "as fast as possible"
            time.sleep(0.006)

            if fishing_time > 2100:
                check_chest()
                break

            # Check for hook
            img = sct.grab(hook_monitor)
            if img.pixel(0, 0)[:3] == target_bgr:
                break

            # FAST SWEEP: Only move if fish_move has changed
            if fish_move != last_move:
                pyautogui.moveTo(fish_move, 825, _pause=False)
                last_move = fish_move

            # Increments/Toggles the sweep target
            fish_move = 600 if fish_move > 1100 else fish_move + 105
            fishing_time += 1

        pyautogui.mouseUp()

        time.sleep(0.5)

        check_popup(sct)

        time.sleep(0.2)
        # Claim and Upgrade
        solid_click(button_x, button_y + 110)
        time.sleep(2)

        # Upgrade
        solid_click(max_depth_x, max_depth_y)
        solid_click(max_fish_x, max_fish_y)


