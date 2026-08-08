"""
Tools package for Study Buddy AI Agent.
Modular LangChain study assistance tools.
"""

from tools.pdf_reader import PDFReaderTool
from tools.summarizer import NotesSummarizerTool
from tools.topic_extractor import TopicExtractionTool
from tools.quiz_generator import QuizGeneratorTool
from tools.evaluator import AnswerEvaluationTool
from tools.flashcards import FlashcardGeneratorTool
from tools.revision_planner import RevisionPlannerTool
from tools.concept_explainer import ConceptExplainerTool
from tools.difficulty import DifficultyLevelTool
from tools.study_schedule import StudyScheduleGeneratorTool

# Alias for backwards compatibility
StudyScheduleTool = StudyScheduleGeneratorTool

__all__ = [
    "PDFReaderTool",
    "NotesSummarizerTool",
    "TopicExtractionTool",
    "QuizGeneratorTool",
    "AnswerEvaluationTool",
    "FlashcardGeneratorTool",
    "RevisionPlannerTool",
    "ConceptExplainerTool",
    "DifficultyLevelTool",
    "StudyScheduleGeneratorTool",
    "StudyScheduleTool",
]
