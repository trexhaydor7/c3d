import OpenGL as gl 
import glfw

def main():
    if not glfw.init():
        return  
    
    window = glfw.create_window(640,480,"taiyaki project", None, None)
    if not window:
        glfw.terminate()
        return

    glfw.make_context_current(window)

    while not glfw.window_should_close(window):
        #Rendering here

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()
if __name__ == "__main__":
    main()
