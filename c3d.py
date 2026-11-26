from OpenGL import GL as gl
from OpenGL.arrays import vbo as vbo_module
import glfw
import numpy as np

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

def main():
    if not glfw.init():
        return  
    window = glfw.create_window(SCREEN_WIDTH,SCREEN_HEIGHT,"taiyaki project", None, None)
    if not window:
        print("Window failed to load")
        glfw.terminate()
        return

    glfw.make_context_current(window)
    gl.glViewport(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT)
    gl.glClearColor(0.0, 0.5, 0.5, 1.0)

    data = np.array([
        [-1.0, 0.0, 0.0],
        [1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
    ], dtype=np.float32)
    vertex_buffer = vbo_module.VBO(data)

    while not glfw.window_should_close(window):
        gl.glClear(gl.GL_COLOR_BUFFER_BIT | gl.GL_DEPTH_BUFFER_BIT)

        vertex_buffer.bind()
        gl.glEnableClientState(gl.GL_VERTEX_ARRAY)
        gl.glVertexPointer(3, gl.GL_FLOAT, 0, vertex_buffer)
        gl.glDrawArrays(gl.GL_TRIANGLES, 0, len(data))
        gl.glDisableClientState(gl.GL_VERTEX_ARRAY)
        vertex_buffer.unbind()

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()
if __name__ == "__main__":
    main()
