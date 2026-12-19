# *******************************************************************************************
#  *
#  *   raylib [core] example - Basic window
#  *
#  *   Welcome to raylib!
#  *
#  *   To test examples, just press F6 and execute raylib_compile_execute script
#  *   Note that compiled executable is placed in the same folder as .c file
#  *
#  *   You can find all basic examples on C:\raylib\raylib\examples folder or
#  *   raylib official webpage: www.raylib.com
#  *
#  *   Enjoy using raylib. :)
#  *
#  *   This example has been created using raylib 1.0 (www.raylib.com)
#  *   raylib is licensed under an unmodified zlib/libpng license (View raylib.h for details)
#  *
#  *   Copyright (c) 2014 Ramon Santamaria (@raysan5)
#  *
#  ********************************************************************************************/

import raylib

def main():
    # Initialization
    #--------------------------------------------------------------------------------------
    screenWidth = 800
    screenHeight = 450
    textColor = raylib.Color.LightGray()
    window = raylib.Window(screenWidth, screenHeight, "raylib [core] example - basic window")

    raylib.SetTargetFPS(60)
    #--------------------------------------------------------------------------------------

    # Main game loop
    while not window.ShouldClose(): # Detect window close button or ESC key
        # Update
        #----------------------------------------------------------------------------------
        # Update your variables here
        #----------------------------------------------------------------------------------

        # Draw
        #----------------------------------------------------------------------------------
        while window.Drawing():
            window.ClearBackground(raylib.Color.RayWhite());
            textColor.DrawText("Congrats! You created your first window!", 190, 200, 20);

        #----------------------------------------------------------------------------------


    return 0;
main()
