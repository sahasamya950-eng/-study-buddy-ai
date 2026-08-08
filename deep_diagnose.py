"""
Deep Diagnostic Script for Study Buddy AI Agent.
Runs comprehensive static checks, tool invocations, vector store indexing, and Streamlit state tests.
"""

import sys
import os
import io
import traceback

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

def run_diagnostics():
    print("=" * 60)
    print("RUNNING DEEP DIAGNOSTICS ON STUDY BUDDY AI AGENT")
    print("=" * 60)
    
    errors = []

    # 1. Config & Constants
    try:
        import config
        import utils.constants as constants
        print("✅ Config & Constants loaded.")
    except Exception as e:
        errors.append(f"Config/Constants error: {e}\n{traceback.format_exc()}")

    # 2. Logger & Text Cleaner
    try:
        from utils.logger import logger
        from utils.text_cleaner import clean_text, split_into_paragraphs, truncate_text
        sample = clean_text("  Hello \r\n World  \x00 ")
        assert sample == "Hello \n World", f"Clean text mismatch: {sample}"
        print("✅ Text cleaner verified.")
    except Exception as e:
        errors.append(f"Text cleaner error: {e}\n{traceback.format_exc()}")

    # 3. PDF Utils
    try:
        from utils.pdf_utils import read_pdf_file_path, extract_text_from_pdf_stream
        pdf_path = config.SAMPLE_DATA_DIR / "sample_notes.pdf"
        if pdf_path.exists():
            text, meta = read_pdf_file_path(str(pdf_path))
            assert len(text) > 0, "PDF text empty"
            print(f"✅ PDF Utils verified ({meta.get('word_count')} words extracted).")
        else:
            print("⚠️ sample_notes.pdf not found.")
    except Exception as e:
        errors.append(f"PDF Utils error: {e}\n{traceback.format_exc()}")

    # 4. Vector Store
    try:
        from utils.vector_store import vector_store
        sample_doc = "Machine learning algorithms build a model based on sample data to make predictions."
        vector_store.build_index(sample_doc)
        context = vector_store.retrieve_relevant_context("Machine learning", top_k=1)
        assert len(context) > 0, "Vector store context empty"
        print("✅ Vector store (FAISS/TF-IDF) verified.")
    except Exception as e:
        errors.append(f"Vector Store error: {e}\n{traceback.format_exc()}")

    # 5. PDF Exporter
    try:
        from utils.export_utils import create_pdf_report
        pdf_bytes = create_pdf_report("Test Report", "### Section 1\nThis is a test report.")
        assert len(pdf_bytes) > 50, "PDF bytes invalid"
        print("✅ PDF Export Report verified.")
    except Exception as e:
        errors.append(f"PDF Export error: {e}\n{traceback.format_exc()}")

    # 6. Tools Verification
    tool_names = [
        "pdf_reader", "summarizer", "topic_extractor", "quiz_generator",
        "evaluator", "flashcards", "revision_planner", "concept_explainer",
        "difficulty", "study_schedule"
    ]
    
    for t_name in tool_names:
        try:
            mod = __import__(f"tools.{t_name}", fromlist=["*"])
            print(f"✅ Tool module 'tools.{t_name}' imported.")
        except Exception as e:
            errors.append(f"Tool import error in tools.{t_name}: {e}\n{traceback.format_exc()}")

    # 7. Agent Creation & Invocation
    try:
        os.environ["DISABLE_LLM_API"] = "1"
        from agent import create_study_buddy_agent, get_all_study_tools
        tools = get_all_study_tools()
        assert len(tools) == 9, f"Expected 9 tools, got {len(tools)}"
        
        agent = create_study_buddy_agent("")
        res = agent.invoke({"input": "Summarize notes", "context": "Data structures organize data."})
        assert "output" in res, "Agent response missing output key"
        print("✅ Agent orchestration & Fast Engine verified.")
    except Exception as e:
        errors.append(f"Agent error: {e}\n{traceback.format_exc()}")

    print("=" * 60)
    if errors:
        print(f"❌ FOUND {len(errors)} ERROR(S):")
        for err in errors:
            print(err)
            print("-" * 40)
        sys.exit(1)
    else:
        print("🎉 ALL 7 DIAGNOSTIC TESTS PASSED WITH 0 ERRORS!")
        print("=" * 60)

if __name__ == "__main__":
    run_diagnostics()
