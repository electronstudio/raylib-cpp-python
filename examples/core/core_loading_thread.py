import threading
import time

import raylib as rl

dataLoaded = False
dataProgress = 0


def LoadDataThread():
    global dataLoaded, dataProgress

    prevTime = time.monotonic()
    timeCounter = 0

    while timeCounter < 5000:
        timeCounter = int((time.monotonic() - prevTime) * 1000)
        dataProgress = timeCounter // 10
        time.sleep(0.001)

    dataLoaded = True


def main():
    global dataLoaded, dataProgress

    screenWidth = 800
    screenHeight = 450

    window = rl.Window(screenWidth, screenHeight, "raylib [core] example - loading thread")

    threadId = None

    STATE_WAITING = 0
    STATE_LOADING = 1
    STATE_FINISHED = 2
    state = STATE_WAITING
    framesCounter = 0

    rl.SetTargetFPS(60)

    while not window.ShouldClose():
        if state == STATE_WAITING:
            if rl.IsKeyPressed(rl.KeyboardKey.KEY_ENTER):
                threadId = threading.Thread(target=LoadDataThread)
                threadId.start()
                state = STATE_LOADING

        elif state == STATE_LOADING:
            framesCounter += 1
            if dataLoaded:
                framesCounter = 0
                state = STATE_FINISHED

        elif state == STATE_FINISHED:
            if rl.IsKeyPressed(rl.KeyboardKey.KEY_ENTER):
                dataLoaded = False
                dataProgress = 0
                state = STATE_WAITING

        rl.BeginDrawing()
        window.ClearBackground(rl.Color.RayWhite())

        if state == STATE_WAITING:
            rl.DrawText(
                "PRESS ENTER to START LOADING DATA",
                150,
                170,
                20,
                rl.Color.DarkGray(),
            )
        elif state == STATE_LOADING:
            rl.DrawRectangle(150, 200, dataProgress, 60, rl.Color.SkyBlue())
            if (framesCounter // 15) % 2:
                rl.DrawText("LOADING DATA...", 240, 210, 40, rl.Color.DarkBlue())
        elif state == STATE_FINISHED:
            rl.DrawRectangle(150, 200, 500, 60, rl.Color.Lime())
            rl.DrawText("DATA LOADED!", 250, 210, 40, rl.Color.Green())

        rl.DrawRectangleLines(150, 200, 500, 60, rl.Color.DarkGray())

        rl.EndDrawing()

    if threadId is not None and threadId.is_alive():
        threadId.join()

    return 0


if __name__ == "__main__":
    main()
