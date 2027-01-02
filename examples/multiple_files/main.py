import raylib as rl
from Player import Player


def main():
    window = rl.Window(640, 480, "raylib-cpp [multiple] example")
    rl.SetTargetFPS(60)

    player = Player()
    while not window.ShouldClose():
        window.BeginDrawing()
        window.ClearBackground(rl.Color.SkyBlue())
        player.Update()
        player.Draw()
        window.EndDrawing()

    return 0


if __name__ == "__main__":
    main()
