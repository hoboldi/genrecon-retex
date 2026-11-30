"""Example Manim scene. Render with: npm run anim -- example.py Example"""

from manim import BLACK, BLUE, Circle, Create, Scene, Square, Transform


class Example(Scene):
    def construct(self):
        square = Square(color=BLUE)
        circle = Circle(color=BLACK)
        self.play(Create(square))
        self.play(Transform(square, circle))
        self.wait()
