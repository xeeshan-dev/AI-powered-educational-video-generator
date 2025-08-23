"""
Animation Generator - Creates Manim animations for educational content.
"""

import manim as m
import numpy as np
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from .concept_analyzer import TeachingStep, ConceptBreakdown


@dataclass
class AnimationScene:
    """Represents a complete Manim scene for a teaching step."""
    scene_name: str
    manim_code: str
    duration: float
    narration_timing: List[float]
    output_file: str


class AnimationGenerator:
    """Generates Manim animations for educational content."""
    
    def __init__(self):
        self.scene_templates = {
            "geometry": self._create_geometry_scene,
            "physics": self._create_physics_scene,
            "calculus": self._create_calculus_scene,
            "statistics": self._create_statistics_scene,
            "algebra": self._create_algebra_scene
        }
    
    def generate_animations(self, breakdown: ConceptBreakdown) -> List[AnimationScene]:
        """Generates animations for all steps in a concept breakdown."""
        animations = []
        
        for step in breakdown.steps:
            scene = self._generate_step_animation(step, breakdown.topic)
            animations.append(scene)
        
        return animations
    
    def _generate_step_animation(self, step: TeachingStep, topic: str) -> AnimationScene:
        """Generates a single animation scene for a teaching step."""
        
        # Get the appropriate scene creator
        scene_creator = self.scene_templates.get(step.animation_type, self._create_generic_scene)
        
        # Generate the Manim code
        manim_code = scene_creator(step, topic)
        
        # Calculate narration timing (evenly distributed)
        narration_timing = np.linspace(0, step.duration, len(step.narration.split('.')) + 1)[:-1]
        
        return AnimationScene(
            scene_name=f"{topic.replace(' ', '_')}_step_{step.step_number}",
            manim_code=manim_code,
            duration=step.duration,
            narration_timing=narration_timing.tolist(),
            output_file=f"output/{topic.replace(' ', '_')}_step_{step.step_number}.mp4"
        )
    
    def _create_geometry_scene(self, step: TeachingStep, topic: str) -> str:
        """Creates geometry-specific Manim scenes."""
        
        if "pythagoras" in topic.lower():
            return self._create_pythagoras_scene(step)
        else:
            return self._create_generic_geometry_scene(step)
    
    def _create_pythagoras_scene(self, step: TeachingStep) -> str:
        """Creates a specific scene for the Pythagorean theorem."""
        
        if step.step_number == 1:
            return self._pythagoras_step_1()
        elif step.step_number == 2:
            return self._pythagoras_step_2()
        elif step.step_number == 3:
            return self._pythagoras_step_3()
        elif step.step_number == 4:
            return self._pythagoras_step_4()
        else:
            return self._create_generic_geometry_scene(step)
    
    def _pythagoras_step_1(self) -> str:
        """Step 1: Introduction to right triangles."""
        return '''
import manim as m
import numpy as np

class PythagorasStep1(m.Scene):
    def construct(self):
        # Create coordinate system
        plane = m.NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-3, 3, 1],
            x_length=8,
            y_length=6,
            background_line_style={
                "stroke_opacity": 0.4
            }
        )
        
        # Create right triangle
        triangle = m.Polygon(
            m.ORIGIN,
            m.RIGHT * 3,
            m.UP * 2,
            color=m.WHITE,
            fill_opacity=0.3
        )
        
        # Labels for sides
        a_label = m.MathTex("a = 3", color=m.YELLOW).next_to(m.RIGHT * 1.5, m.DOWN)
        b_label = m.MathTex("b = 2", color=m.YELLOW).next_to(m.UP * 1, m.LEFT)
        c_label = m.MathTex("c", color=m.YELLOW).next_to(m.RIGHT * 1.5 + m.UP * 1, m.UP + m.RIGHT)
        
        # Right angle symbol
        right_angle = m.RightAngle(
            triangle.get_edge_center(m.RIGHT),
            triangle.get_edge_center(m.UP),
            length=0.3,
            color=m.RED
        )
        
        # Animation sequence
        self.play(m.Create(plane), run_time=1)
        self.play(m.Create(triangle), run_time=2)
        self.play(m.Create(right_angle), run_time=1)
        self.play(
            m.Write(a_label),
            m.Write(b_label),
            run_time=1.5
        )
        self.play(m.Write(c_label), run_time=1)
        
        # Highlight hypotenuse
        hypotenuse = m.Line(m.ORIGIN, m.RIGHT * 3 + m.UP * 2, color=m.YELLOW, stroke_width=8)
        self.play(m.Create(hypotenuse), run_time=1.5)
        
        self.wait(1)
'''
    
    def _pythagoras_step_2(self) -> str:
        """Step 2: Squares on each side."""
        return '''
import manim as m
import numpy as np

class PythagorasStep2(m.Scene):
    def construct(self):
        # Create triangle
        triangle = m.Polygon(
            m.ORIGIN,
            m.RIGHT * 3,
            m.UP * 2,
            color=m.WHITE,
            fill_opacity=0.3
        )
        
        # Create squares on each side
        square_a = m.Square(side_length=3, color=m.BLUE, fill_opacity=0.2)
        square_a.move_to(m.RIGHT * 1.5)
        
        square_b = m.Square(side_length=2, color=m.GREEN, fill_opacity=0.2)
        square_b.move_to(m.UP * 1)
        
        # Calculate hypotenuse length
        c_length = np.sqrt(3**2 + 2**2)
        square_c = m.Square(side_length=c_length, color=m.RED, fill_opacity=0.2)
        square_c.move_to(m.RIGHT * 1.5 + m.UP * 1)
        
        # Area labels
        area_a = m.MathTex("a^2 = 9", color=m.BLUE).next_to(square_a, m.DOWN)
        area_b = m.MathTex("b^2 = 4", color=m.GREEN).next_to(square_b, m.LEFT)
        area_c = m.MathTex(f"c^2 = {c_length**2:.1f}", color=m.RED).next_to(square_c, m.UP + m.RIGHT)
        
        # Animation sequence
        self.play(m.Create(triangle), run_time=1)
        self.play(m.Create(square_a), run_time=1.5)
        self.play(m.Write(area_a), run_time=1)
        self.play(m.Create(square_b), run_time=1.5)
        self.play(m.Write(area_b), run_time=1)
        self.play(m.Create(square_c), run_time=1.5)
        self.play(m.Write(area_c), run_time=1)
        
        # Show the relationship
        equation = m.MathTex("a^2 + b^2 = c^2", color=m.YELLOW).to_edge(m.DOWN)
        self.play(m.Write(equation), run_time=2)
        
        self.wait(1)
'''
    
    def _pythagoras_step_3(self) -> str:
        """Step 3: Demonstrating the relationship."""
        return '''
import manim as m
import numpy as np

class PythagorasStep3(m.Scene):
    def construct(self):
        # Create triangle with measurements
        triangle = m.Polygon(
            m.ORIGIN,
            m.RIGHT * 3,
            m.UP * 2,
            color=m.WHITE,
            fill_opacity=0.3
        )
        
        # Side measurements
        a_measure = m.Line(m.ORIGIN, m.RIGHT * 3, color=m.BLUE, stroke_width=4)
        b_measure = m.Line(m.RIGHT * 3, m.RIGHT * 3 + m.UP * 2, color=m.GREEN, stroke_width=4)
        c_measure = m.Line(m.ORIGIN, m.RIGHT * 3 + m.UP * 2, color=m.RED, stroke_width=4)
        
        # Labels
        a_label = m.MathTex("a = 3", color=m.BLUE).next_to(a_measure, m.DOWN)
        b_label = m.MathTex("b = 2", color=m.GREEN).next_to(b_measure, m.RIGHT)
        c_label = m.MathTex("c = \\sqrt{13}", color=m.RED).next_to(c_measure, m.UP + m.LEFT)
        
        # Calculation
        calc1 = m.MathTex("a^2 = 3^2 = 9", color=m.BLUE).to_edge(m.UP).shift(m.LEFT * 2)
        calc2 = m.MathTex("b^2 = 2^2 = 4", color=m.GREEN).next_to(calc1, m.DOWN)
        calc3 = m.MathTex("a^2 + b^2 = 9 + 4 = 13", color=m.YELLOW).next_to(calc2, m.DOWN)
        calc4 = m.MathTex("c^2 = (\\sqrt{13})^2 = 13", color=m.RED).next_to(calc3, m.DOWN)
        
        # Verification
        verification = m.MathTex("\\checkmark", color=m.GREEN, font_size=72).next_to(calc4, m.RIGHT)
        
        # Animation sequence
        self.play(m.Create(triangle), run_time=1)
        self.play(m.Create(a_measure), m.Write(a_label), run_time=1.5)
        self.play(m.Create(b_measure), m.Write(b_label), run_time=1.5)
        self.play(m.Create(c_measure), m.Write(c_label), run_time=1.5)
        
        # Show calculations
        self.play(m.Write(calc1), run_time=1)
        self.play(m.Write(calc2), run_time=1)
        self.play(m.Write(calc3), run_time=1.5)
        self.play(m.Write(calc4), run_time=1.5)
        self.play(m.Write(verification), run_time=1)
        
        self.wait(2)
'''
    
    def _pythagoras_step_4(self) -> str:
        """Step 4: Practical application."""
        return '''
import manim as m
import numpy as np

class PythagorasStep4(m.Scene):
    def construct(self):
        # Create a real-world example: ladder against wall
        wall = m.Line(m.UP * 3, m.ORIGIN, color=m.GRAY, stroke_width=8)
        ground = m.Line(m.ORIGIN, m.RIGHT * 4, color=m.BROWN, stroke_width=8)
        
        # Ladder
        ladder = m.Line(m.ORIGIN, m.RIGHT * 3 + m.UP * 2.5, color=m.BLUE, stroke_width=6)
        
        # Measurements
        base_measure = m.Line(m.ORIGIN, m.RIGHT * 3, color=m.YELLOW, stroke_width=4)
        height_measure = m.Line(m.RIGHT * 3, m.RIGHT * 3 + m.UP * 2.5, color=m.YELLOW, stroke_width=4)
        
        # Labels
        base_label = m.MathTex("3\\text{ m}", color=m.YELLOW).next_to(base_measure, m.DOWN)
        height_label = m.MathTex("2.5\\text{ m}", color=m.YELLOW).next_to(height_measure, m.RIGHT)
        
        # Problem setup
        problem = m.Text("Find the length of the ladder", color=m.WHITE).to_edge(m.UP)
        
        # Solution
        solution1 = m.MathTex("c^2 = a^2 + b^2", color=m.WHITE).to_edge(m.DOWN).shift(m.LEFT * 3)
        solution2 = m.MathTex("c^2 = 3^2 + 2.5^2", color=m.WHITE).next_to(solution1, m.DOWN)
        solution3 = m.MathTex("c^2 = 9 + 6.25 = 15.25", color=m.WHITE).next_to(solution2, m.DOWN)
        solution4 = m.MathTex("c = \\sqrt{15.25} \\approx 3.9\\text{ m}", color=m.GREEN).next_to(solution3, m.DOWN)
        
        # Animation sequence
        self.play(m.Write(problem), run_time=1)
        self.play(m.Create(wall), m.Create(ground), run_time=1.5)
        self.play(m.Create(ladder), run_time=1.5)
        self.play(m.Create(base_measure), m.Write(base_label), run_time=1)
        self.play(m.Create(height_measure), m.Write(height_label), run_time=1)
        
        # Show solution
        self.play(m.Write(solution1), run_time=1.5)
        self.play(m.Write(solution2), run_time=1.5)
        self.play(m.Write(solution3), run_time=1.5)
        self.play(m.Write(solution4), run_time=2)
        
        self.wait(2)
'''
    
    def _create_physics_scene(self, step: TeachingStep, topic: str) -> str:
        """Creates physics-specific Manim scenes."""
        if "newton" in topic.lower():
            return self._create_newton_scene(step)
        else:
            return self._create_generic_physics_scene(step)
    
    def _create_newton_scene(self, step: TeachingStep) -> str:
        """Creates a specific scene for Newton's laws."""
        if step.step_number == 1:
            return self._newton_step_1()
        elif step.step_number == 2:
            return self._newton_step_2()
        elif step.step_number == 3:
            return self._newton_step_3()
        elif step.step_number == 4:
            return self._newton_step_4()
        else:
            return self._create_generic_physics_scene(step)
    
    def _newton_step_1(self) -> str:
        """Step 1: Introduction to forces."""
        return '''
import manim as m
import numpy as np

class NewtonStep1(m.Scene):
    def construct(self):
        # Create a box
        box = m.Square(side_length=1, color=m.WHITE, fill_opacity=0.5)
        box.move_to(m.LEFT * 2)
        
        # Force arrows
        force_right = m.Arrow(
            start=box.get_left(),
            end=box.get_left() + m.RIGHT * 2,
            color=m.RED,
            buff=0.1
        )
        
        force_left = m.Arrow(
            start=box.get_right(),
            end=box.get_right() + m.LEFT * 1.5,
            color=m.BLUE,
            buff=0.1
        )
        
        # Force labels
        f1_label = m.MathTex("F_1", color=m.RED).next_to(force_right, m.UP)
        f2_label = m.MathTex("F_2", color=m.BLUE).next_to(force_left, m.UP)
        
        # Net force
        net_force = m.Arrow(
            start=box.get_center(),
            end=box.get_center() + m.RIGHT * 0.5,
            color=m.YELLOW,
            buff=0.1
        )
        net_label = m.MathTex("F_{net}", color=m.YELLOW).next_to(net_force, m.UP)
        
        # Title
        title = m.Text("Forces and Motion", color=m.WHITE).to_edge(m.UP)
        
        # Animation sequence
        self.play(m.Write(title), run_time=1)
        self.play(m.Create(box), run_time=1)
        self.play(m.Create(force_right), m.Write(f1_label), run_time=1.5)
        self.play(m.Create(force_left), m.Write(f2_label), run_time=1.5)
        self.play(m.Create(net_force), m.Write(net_label), run_time=1.5)
        
        # Show motion
        self.play(box.animate.shift(m.RIGHT * 2), run_time=2)
        
        self.wait(1)
'''
    
    def _create_calculus_scene(self, step: TeachingStep, topic: str) -> str:
        """Creates calculus-specific Manim scenes."""
        if "derivative" in topic.lower():
            return self._create_derivative_scene(step)
        else:
            return self._create_generic_calculus_scene(step)
    
    def _create_derivative_scene(self, step: TeachingStep) -> str:
        """Creates a specific scene for derivatives."""
        if step.step_number == 1:
            return self._derivative_step_1()
        elif step.step_number == 2:
            return self._derivative_step_2()
        elif step.step_number == 3:
            return self._derivative_step_3()
        elif step.step_number == 4:
            return self._derivative_step_4()
        else:
            return self._create_generic_calculus_scene(step)
    
    def _derivative_step_1(self) -> str:
        """Step 1: Understanding slope."""
        return '''
import manim as m
import numpy as np

class DerivativeStep1(m.Scene):
    def construct(self):
        # Create coordinate system
        plane = m.NumberPlane(
            x_range=[-2, 4, 1],
            y_range=[-1, 5, 1],
            x_length=6,
            y_length=6,
            background_line_style={"stroke_opacity": 0.4}
        )
        
        # Create a line
        line = m.Line(
            start=m.LEFT * 2 + m.DOWN,
            end=m.RIGHT * 3 + m.UP * 4,
            color=m.BLUE,
            stroke_width=4
        )
        
        # Slope triangle
        triangle = m.Polygon(
            m.ORIGIN,
            m.RIGHT * 2,
            m.RIGHT * 2 + m.UP * 2,
            color=m.YELLOW,
            fill_opacity=0.3
        )
        
        # Labels
        rise_label = m.MathTex("\\Delta y = 2", color=m.YELLOW).next_to(m.UP, m.LEFT)
        run_label = m.MathTex("\\Delta x = 2", color=m.YELLOW).next_to(m.RIGHT, m.DOWN)
        slope_label = m.MathTex("m = \\frac{\\Delta y}{\\Delta x} = 1", color=m.WHITE).to_edge(m.DOWN)
        
        # Animation sequence
        self.play(m.Create(plane), run_time=1)
        self.play(m.Create(line), run_time=2)
        self.play(m.Create(triangle), run_time=1.5)
        self.play(m.Write(rise_label), m.Write(run_label), run_time=1.5)
        self.play(m.Write(slope_label), run_time=2)
        
        self.wait(1)
'''
    
    def _create_statistics_scene(self, step: TeachingStep, topic: str) -> str:
        """Creates statistics-specific Manim scenes."""
        return self._create_generic_statistics_scene(step)
    
    def _create_generic_statistics_scene(self, step: TeachingStep) -> str:
        """Creates a generic statistics scene."""
        return '''
import manim as m
import numpy as np

class GenericStatisticsScene(m.Scene):
    def construct(self):
        # Create a simple bar chart
        data = [3, 7, 2, 8, 5]
        bars = []
        
        for i, value in enumerate(data):
            bar = m.Rectangle(
                width=0.8,
                height=value * 0.3,
                color=m.BLUE,
                fill_opacity=0.7
            )
            bar.move_to(m.LEFT * 2 + m.RIGHT * i + m.UP * value * 0.15)
            bars.append(bar)
        
        # Labels
        title = m.Text("Data Visualization", color=m.WHITE).to_edge(m.UP)
        
        # Animation sequence
        self.play(m.Write(title), run_time=1)
        for bar in bars:
            self.play(m.Create(bar), run_time=0.5)
        
        self.wait(2)
'''
    
    def _create_generic_geometry_scene(self, step: TeachingStep) -> str:
        """Creates a generic geometry scene."""
        return '''
import manim as m
import numpy as np

class GenericGeometryScene(m.Scene):
    def construct(self):
        # Create a simple shape
        shape = m.Circle(radius=1, color=m.BLUE, fill_opacity=0.3)
        
        # Title
        title = m.Text("Geometry", color=m.WHITE).to_edge(m.UP)
        
        # Animation sequence
        self.play(m.Write(title), run_time=1)
        self.play(m.Create(shape), run_time=2)
        
        self.wait(2)
'''
    
    def _create_generic_physics_scene(self, step: TeachingStep) -> str:
        """Creates a generic physics scene."""
        return '''
import manim as m
import numpy as np

class GenericPhysicsScene(m.Scene):
    def construct(self):
        # Create a simple physics diagram
        object_1 = m.Circle(radius=0.5, color=m.RED, fill_opacity=0.7)
        object_2 = m.Circle(radius=0.5, color=m.BLUE, fill_opacity=0.7)
        object_2.move_to(m.RIGHT * 2)
        
        # Force arrow
        force = m.Arrow(
            start=object_1.get_right(),
            end=object_2.get_left(),
            color=m.YELLOW,
            buff=0.1
        )
        
        # Title
        title = m.Text("Physics", color=m.WHITE).to_edge(m.UP)
        
        # Animation sequence
        self.play(m.Write(title), run_time=1)
        self.play(m.Create(object_1), m.Create(object_2), run_time=1.5)
        self.play(m.Create(force), run_time=1.5)
        
        self.wait(2)
'''
    
    def _create_generic_calculus_scene(self, step: TeachingStep) -> str:
        """Creates a generic calculus scene."""
        return '''
import manim as m
import numpy as np

class GenericCalculusScene(m.Scene):
    def construct(self):
        # Create coordinate system
        plane = m.NumberPlane(
            x_range=[-3, 3, 1],
            y_range=[-2, 2, 1],
            x_length=6,
            y_length=4,
            background_line_style={"stroke_opacity": 0.4}
        )
        
        # Create a simple function
        def func(x):
            return 0.5 * x**2
        
        graph = plane.plot(func, color=m.BLUE, stroke_width=3)
        
        # Title
        title = m.Text("Calculus", color=m.WHITE).to_edge(m.UP)
        
        # Animation sequence
        self.play(m.Write(title), run_time=1)
        self.play(m.Create(plane), run_time=1)
        self.play(m.Create(graph), run_time=2)
        
        self.wait(2)
'''
    
    def _create_algebra_scene(self, step: TeachingStep, topic: str) -> str:
        """Creates algebra-specific Manim scenes."""
        return '''
import manim as m
import numpy as np

class GenericAlgebraScene(m.Scene):
    def construct(self):
        # Create an equation
        equation = m.MathTex("2x + 3 = 7", color=m.WHITE)
        solution1 = m.MathTex("2x = 4", color=m.YELLOW).next_to(equation, m.DOWN)
        solution2 = m.MathTex("x = 2", color=m.GREEN).next_to(solution1, m.DOWN)
        
        # Title
        title = m.Text("Algebra", color=m.WHITE).to_edge(m.UP)
        
        # Animation sequence
        self.play(m.Write(title), run_time=1)
        self.play(m.Write(equation), run_time=2)
        self.play(m.Write(solution1), run_time=1.5)
        self.play(m.Write(solution2), run_time=1.5)
        
        self.wait(2)
'''
    
    def _create_generic_scene(self, step: TeachingStep, topic: str) -> str:
        """Creates a generic scene for any topic."""
        return '''
import manim as m
import numpy as np

class GenericScene(m.Scene):
    def construct(self):
        # Create a simple title
        title = m.Text("Educational Content", color=m.WHITE).to_edge(m.UP)
        
        # Create some basic shapes
        circle = m.Circle(radius=0.5, color=m.BLUE, fill_opacity=0.3)
        square = m.Square(side_length=1, color=m.RED, fill_opacity=0.3)
        square.move_to(m.RIGHT * 2)
        
        # Animation sequence
        self.play(m.Write(title), run_time=1)
        self.play(m.Create(circle), run_time=1)
        self.play(m.Create(square), run_time=1)
        
        self.wait(2)
'''