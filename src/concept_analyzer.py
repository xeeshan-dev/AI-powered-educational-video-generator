"""
Concept Analyzer - Breaks down educational topics into teachable steps
and generates animation scripts for Manim.
"""

import re
from typing import List, Dict, Any, Tuple
from dataclasses import dataclass
from enum import Enum


class AnimationType(Enum):
    GEOMETRY = "geometry"
    ALGEBRA = "algebra"
    CALCULUS = "calculus"
    PHYSICS = "physics"
    STATISTICS = "statistics"
    DATA_SCIENCE = "data_science"


@dataclass
class TeachingStep:
    """Represents a single teaching step in the educational video."""
    step_number: int
    title: str
    description: str
    animation_type: str
    duration: float  # in seconds
    narration: str
    visual_elements: List[str]
    code_requirements: List[str]


@dataclass
class ConceptBreakdown:
    """Complete breakdown of an educational concept."""
    topic: str
    difficulty_level: str
    target_audience: str
    total_duration: float
    steps: List[TeachingStep]
    prerequisites: List[str]
    learning_objectives: List[str]


class ConceptAnalyzer:
    """Analyzes educational concepts and generates teaching breakdowns."""
    
    def __init__(self):
        self.concept_patterns = {
            "pythagoras": {
                "type": AnimationType.GEOMETRY,
                "steps": [
                    "introduce_right_triangle",
                    "show_squares_on_sides", 
                    "demonstrate_relationship",
                    "prove_theorem"
                ]
            },
            "newton": {
                "type": AnimationType.PHYSICS,
                "steps": [
                    "introduce_force_concept",
                    "show_motion_examples",
                    "demonstrate_laws",
                    "apply_to_real_world"
                ]
            },
            "derivative": {
                "type": AnimationType.CALCULUS,
                "steps": [
                    "introduce_slope_concept",
                    "show_tangent_lines",
                    "demonstrate_limit_process",
                    "show_derivative_formula"
                ]
            },
            "statistics": {
                "type": AnimationType.STATISTICS,
                "steps": [
                    "introduce_data_concept",
                    "show_distributions",
                    "demonstrate_central_tendency",
                    "show_variability"
                ]
            }
        }
    
    def analyze_concept(self, topic: str, difficulty: str = "intermediate") -> ConceptBreakdown:
        """Analyzes a topic and returns a complete teaching breakdown."""
        
        topic_lower = topic.lower()
        
        # Detect concept type
        concept_type = self._detect_concept_type(topic_lower)
        
        # Generate steps based on concept type
        steps = self._generate_steps(topic, concept_type, difficulty)
        
        # Calculate total duration
        total_duration = sum(step.duration for step in steps)
        
        # Generate learning objectives
        learning_objectives = self._generate_learning_objectives(topic, concept_type)
        
        return ConceptBreakdown(
            topic=topic,
            difficulty_level=difficulty,
            target_audience="high school to undergraduate students",
            total_duration=total_duration,
            steps=steps,
            prerequisites=self._get_prerequisites(concept_type),
            learning_objectives=learning_objectives
        )
    
    def _detect_concept_type(self, topic: str) -> AnimationType:
        """Detects the type of concept based on keywords."""
        if any(word in topic for word in ["triangle", "pythagoras", "geometry", "shape"]):
            return AnimationType.GEOMETRY
        elif any(word in topic for word in ["newton", "force", "motion", "physics"]):
            return AnimationType.PHYSICS
        elif any(word in topic for word in ["derivative", "integral", "calculus", "slope"]):
            return AnimationType.CALCULUS
        elif any(word in topic for word in ["statistics", "data", "mean", "median", "graph"]):
            return AnimationType.STATISTICS
        elif any(word in topic for word in ["equation", "algebra", "solve", "variable"]):
            return AnimationType.ALGEBRA
        else:
            return AnimationType.GEOMETRY  # Default
    
    def _generate_steps(self, topic: str, concept_type: AnimationType, difficulty: str) -> List[TeachingStep]:
        """Generates teaching steps based on concept type."""
        
        if "pythagoras" in topic.lower():
            return self._generate_pythagoras_steps()
        elif "newton" in topic.lower():
            return self._generate_newton_steps()
        elif "derivative" in topic.lower():
            return self._generate_derivative_steps()
        elif "statistics" in topic.lower():
            return self._generate_statistics_steps()
        else:
            return self._generate_generic_steps(topic, concept_type)
    
    def _generate_pythagoras_steps(self) -> List[TeachingStep]:
        """Generates steps for teaching the Pythagorean theorem."""
        return [
            TeachingStep(
                step_number=1,
                title="Introduction to Right Triangles",
                description="Show a right triangle and label its parts",
                animation_type="geometry",
                duration=8.0,
                narration="Welcome! Today we'll explore one of the most famous theorems in mathematics - the Pythagorean theorem. Let's start with a right triangle. Notice the right angle here, and the three sides: the two legs and the hypotenuse.",
                visual_elements=["right_triangle", "angle_labels", "side_labels"],
                code_requirements=["triangle_creation", "labeling"]
            ),
            TeachingStep(
                step_number=2,
                title="Squares on Each Side",
                description="Draw squares on each side of the triangle",
                animation_type="geometry",
                duration=12.0,
                narration="Now, let's draw squares on each side of our triangle. The Pythagorean theorem states that the area of the square on the hypotenuse equals the sum of the areas of the squares on the other two sides.",
                visual_elements=["square_on_hypotenuse", "squares_on_legs", "area_labels"],
                code_requirements=["square_construction", "area_calculation"]
            ),
            TeachingStep(
                step_number=3,
                title="Demonstrating the Relationship",
                description="Show that a² + b² = c²",
                animation_type="geometry",
                duration=15.0,
                narration="Let's measure the sides. If we call the legs 'a' and 'b', and the hypotenuse 'c', then a² plus b² equals c². Watch as we verify this relationship!",
                visual_elements=["measurements", "equation_display", "verification"],
                code_requirements=["measurement_animation", "equation_animation"]
            ),
            TeachingStep(
                step_number=4,
                title="Practical Application",
                description="Show a real-world example",
                animation_type="geometry",
                duration=10.0,
                narration="This theorem is incredibly useful! For example, if you know two sides of a right triangle, you can always find the third. This applies to everything from construction to navigation.",
                visual_elements=["real_world_example", "calculation_demo"],
                code_requirements=["example_problem", "solution_animation"]
            )
        ]
    
    def _generate_newton_steps(self) -> List[TeachingStep]:
        """Generates steps for teaching Newton's laws."""
        return [
            TeachingStep(
                step_number=1,
                title="Introduction to Forces",
                description="Explain what forces are and how they affect motion",
                animation_type="physics",
                duration=10.0,
                narration="Today we'll explore Newton's three laws of motion, which describe how objects move when forces act upon them. A force is any push or pull that can change an object's motion.",
                visual_elements=["force_arrows", "object_motion", "vector_display"],
                code_requirements=["force_visualization", "motion_animation"]
            ),
            TeachingStep(
                step_number=2,
                title="First Law - Inertia",
                description="Demonstrate objects at rest and in motion",
                animation_type="physics",
                duration=12.0,
                narration="Newton's first law states that an object at rest stays at rest, and an object in motion stays in motion, unless acted upon by an external force. This is called inertia.",
                visual_elements=["stationary_object", "moving_object", "friction_effect"],
                code_requirements=["inertia_demo", "friction_animation"]
            ),
            TeachingStep(
                step_number=3,
                title="Second Law - F = ma",
                description="Show the relationship between force, mass, and acceleration",
                animation_type="physics",
                duration=15.0,
                narration="The second law tells us that force equals mass times acceleration. The same force applied to a lighter object produces more acceleration than when applied to a heavier object.",
                visual_elements=["force_mass_relationship", "acceleration_comparison"],
                code_requirements=["force_mass_animation", "acceleration_demo"]
            ),
            TeachingStep(
                step_number=4,
                title="Third Law - Action and Reaction",
                description="Demonstrate equal and opposite forces",
                animation_type="physics",
                duration=10.0,
                narration="For every action, there is an equal and opposite reaction. When you push on a wall, the wall pushes back on you with equal force.",
                visual_elements=["action_reaction_pairs", "force_balance"],
                code_requirements=["reaction_force_animation"]
            )
        ]
    
    def _generate_derivative_steps(self) -> List[TeachingStep]:
        """Generates steps for teaching derivatives."""
        return [
            TeachingStep(
                step_number=1,
                title="Understanding Slope",
                description="Review the concept of slope and rate of change",
                animation_type="calculus",
                duration=10.0,
                narration="Derivatives are all about rates of change. Let's start by understanding slope - how steep a line is. The slope tells us how much y changes for each unit change in x.",
                visual_elements=["line_graph", "slope_triangle", "rise_over_run"],
                code_requirements=["slope_visualization", "coordinate_system"]
            ),
            TeachingStep(
                step_number=2,
                title="Tangent Lines",
                description="Show how tangent lines approximate curves",
                animation_type="calculus",
                duration=12.0,
                narration="For curved functions, the slope changes at every point. A tangent line touches the curve at exactly one point and has the same slope as the curve at that point.",
                visual_elements=["curve_function", "tangent_lines", "point_highlighting"],
                code_requirements=["curve_plotting", "tangent_animation"]
            ),
            TeachingStep(
                step_number=3,
                title="The Limit Process",
                description="Demonstrate how derivatives are calculated using limits",
                animation_type="calculus",
                duration=15.0,
                narration="The derivative is the limit of the slope of secant lines as the points get closer together. This gives us the instantaneous rate of change.",
                visual_elements=["secant_lines", "limit_process", "derivative_definition"],
                code_requirements=["secant_animation", "limit_visualization"]
            ),
            TeachingStep(
                step_number=4,
                title="Derivative Rules",
                description="Show common derivative rules and their applications",
                animation_type="calculus",
                duration=10.0,
                narration="Once we understand the concept, we can use rules to find derivatives quickly. The derivative of x² is 2x, and the derivative of a constant is zero.",
                visual_elements=["derivative_rules", "example_calculations"],
                code_requirements=["rule_display", "calculation_animation"]
            )
        ]
    
    def _generate_statistics_steps(self) -> List[TeachingStep]:
        """Generates steps for teaching basic statistics."""
        return [
            TeachingStep(
                step_number=1,
                title="Introduction to Data",
                description="Explain what data is and how we collect it",
                animation_type="statistics",
                duration=8.0,
                narration="Statistics helps us make sense of data. Data can be numbers, categories, or measurements. Today we'll learn how to organize and analyze data effectively.",
                visual_elements=["data_points", "data_collection", "data_types"],
                code_requirements=["data_visualization", "scatter_plot"]
            ),
            TeachingStep(
                step_number=2,
                title="Central Tendency",
                description="Explain mean, median, and mode",
                animation_type="statistics",
                duration=12.0,
                narration="Central tendency measures tell us where the 'center' of our data is. The mean is the average, the median is the middle value, and the mode is the most frequent value.",
                visual_elements=["mean_calculation", "median_finding", "mode_identification"],
                code_requirements=["central_tendency_animation", "number_line"]
            ),
            TeachingStep(
                step_number=3,
                title="Data Distributions",
                description="Show different types of data distributions",
                animation_type="statistics",
                duration=15.0,
                narration="Data can be distributed in many ways. Some distributions are symmetric, others are skewed. Understanding the shape helps us interpret the data better.",
                visual_elements=["normal_distribution", "skewed_distributions", "histogram"],
                code_requirements=["distribution_plotting", "histogram_animation"]
            ),
            TeachingStep(
                step_number=4,
                title="Variability",
                description="Explain standard deviation and variance",
                animation_type="statistics",
                duration=10.0,
                narration="Variability measures how spread out our data is. Standard deviation tells us, on average, how far data points are from the mean.",
                visual_elements=["deviation_lines", "standard_deviation", "variance_calculation"],
                code_requirements=["variability_animation", "deviation_visualization"]
            )
        ]
    
    def _generate_generic_steps(self, topic: str, concept_type: AnimationType) -> List[TeachingStep]:
        """Generates generic steps for any topic."""
        return [
            TeachingStep(
                step_number=1,
                title=f"Introduction to {topic}",
                description=f"Basic introduction to {topic}",
                animation_type=concept_type.value,
                duration=10.0,
                narration=f"Welcome! Today we'll explore {topic}. This is a fundamental concept that will help you understand many other topics.",
                visual_elements=["basic_visualization"],
                code_requirements=["intro_animation"]
            ),
            TeachingStep(
                step_number=2,
                title=f"Key Concepts of {topic}",
                description=f"Main ideas and principles",
                animation_type=concept_type.value,
                duration=12.0,
                narration=f"Let's break down the key concepts of {topic}. Understanding these fundamentals is crucial for mastery.",
                visual_elements=["concept_diagrams"],
                code_requirements=["concept_animation"]
            ),
            TeachingStep(
                step_number=3,
                title=f"Examples and Applications",
                description=f"Real-world applications",
                animation_type=concept_type.value,
                duration=15.0,
                narration=f"Now let's see how {topic} applies in the real world. These examples will help solidify your understanding.",
                visual_elements=["example_visualizations"],
                code_requirements=["example_animation"]
            )
        ]
    
    def _get_prerequisites(self, concept_type: AnimationType) -> List[str]:
        """Returns prerequisites for a given concept type."""
        prerequisites = {
            AnimationType.GEOMETRY: ["Basic geometry", "Understanding of shapes", "Area and perimeter"],
            AnimationType.PHYSICS: ["Basic algebra", "Understanding of motion", "Force concepts"],
            AnimationType.CALCULUS: ["Algebra", "Functions", "Graphing"],
            AnimationType.STATISTICS: ["Basic arithmetic", "Data interpretation", "Graphing"],
            AnimationType.ALGEBRA: ["Basic arithmetic", "Variables", "Equations"]
        }
        return prerequisites.get(concept_type, ["Basic mathematics"])
    
    def _generate_learning_objectives(self, topic: str, concept_type: AnimationType) -> List[str]:
        """Generates learning objectives for the topic."""
        return [
            f"Understand the fundamental concepts of {topic}",
            f"Apply {topic} to solve problems",
            f"Recognize real-world applications of {topic}",
            f"Develop confidence in working with {topic}"
        ]